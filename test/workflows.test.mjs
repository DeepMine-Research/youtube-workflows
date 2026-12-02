import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { runInNewContext } from 'node:vm';

const ids = ['youtube-channel-monitor','youtube-transcript-summarizer','youtube-comment-sentiment'];
const workflows = Object.fromEntries(ids.map(id=>[id,JSON.parse(readFileSync(new URL('../n8n/'+id+'.json',import.meta.url)))]));
const named = (wf,name) => wf.nodes.find(n=>n.name===name);
const plain = o=>JSON.parse(JSON.stringify(o));

function run(wf,name,current={},other={},substitute=s=>s) {
  const node = named(wf,name);
  return plain(runInNewContext('(function(){\n'+substitute(node.parameters.jsCode)+'\n})()',{
    $input:{first:()=>({json:current})},
    $:name=>({first:()=>({json:other[name]})}),
  },{timeout:1000}));
}

for (const [id,wf] of Object.entries(workflows)) {
  test(id+' graph, charges and inactive state',()=>{
    assert.equal(wf.active,false);
    assert.equal(wf.settings.timezone,'UTC');
    assert.equal(new Set(wf.nodes.map(n=>n.name)).size,wf.nodes.length);
    assert.equal(new Set(wf.nodes.map(n=>n.id)).size,wf.nodes.length);
    assert.ok(wf.nodes.every(n=>!n.credentials));
    for (const [name,x] of Object.entries(wf.connections)) {
      assert.ok(named(wf,name));
      if (x.main.length > 1) assert.equal(named(wf,name).type,'n8n-nodes-base.if');
      for (const edge of x.main.flat()) {
        assert.ok(named(wf,edge.node));
        assert.equal(edge.index,0);
        assert.equal(edge.type,'main');
      }
    }
    const todo = wf.nodes.filter(n=>n.type.endsWith('Trigger')).map(n=>n.name);
    const reached = new Set(todo);
    while (todo.length) {
      const name=todo.pop();
      for (const e of wf.connections[name]?.main.flat() ?? []) {
        if (!reached.has(e.node)) {
          reached.add(e.node);
          todo.push(e.node);
        }
      }
    }
    assert.equal(reached.size,wf.nodes.length);
    assert.match(named(wf,'Start Actor').parameters.url,/maxTotalChargeUsd=0\.10$/);
    assert.deepEqual(wf.connections['Run Still Active?'].main.map(e=>e[0].node),['Wait 10 Seconds','Confirm Actor Succeeded']);
    assert.throws(()=>run(wf,'Confirm Actor Succeeded',{data:{id:'demo',status:'FAILED'}}),/FAILED/);
    assert.deepEqual(run(wf,'Confirm Actor Succeeded',{data:{status:'SUCCEEDED',defaultDatasetId:'fixture'}}),
      [{json:{datasetId:'fixture'}}]);
  });
}

test('channel prepares stable cited upserts and escapes Slack labels',()=>{
  const wf=workflows['youtube-channel-monitor'];
  assert.throws(()=>run(wf,'Set Channel and Destinations'),/Set an HTTPS RAG/);
  const edited=run(wf,'Set Channel and Destinations',{}, {},s=>s
    .replace('example.com/replace-with-your-rag-ingestion-path','ingest.example.org/webhook')
    .replace('REPLACE_WITH_SLACK_CHANNEL_ID','C012345678'));
  assert.equal(edited[0].json.input.maxResults,5);
  const node='Prepare Cited RAG Documents';
  const res=run(wf,node,{body:[
    {title:'A | B <test>',url:'https://youtu.be/aircAruvnKk?si=tag',text:'Details',date:'2026-12-01'},
    {title:'Duplicate',url:'https://www.youtube.com/watch?v=aircAruvnKk'},
    {title:'Other',url:'https://youtu.be.evil.example/aircAruvnKk'},
  ]});
  const doc=res[0].json.documents[0];
  assert.equal(res[0].json.documents.length,1);
  assert.equal(doc.id,'youtube:aircAruvnKk');
  assert.equal(doc.source,'https://www.youtube.com/watch?v=aircAruvnKk');
  assert.match(doc.page_content,/Details/);
  assert.deepEqual(run(wf,node,{body:[]}),[]);
  const slack=run(wf,'Format Slack Digest',{}, {[node]:res[0].json})[0].json.text;
  assert.match(slack,/A ¦ B &lt;test&gt;/);
  assert.equal(wf.connections['Upsert Documents in RAG'].main[0][0].node,'Format Slack Digest');
});

// Responses API objects are fixtures; these tests never invoke any external service.
const response = value=>({status:'completed',output:[{type:'message',content:[{type:'output_text',text:JSON.stringify(value)}]}]});
test('transcript uses Actor segment seconds and falls back to an untimed citation',()=>{
  const wf=workflows['youtube-transcript-summarizer'];
  const n='Prepare Bounded Transcript';
  const [empty]=run(wf,n,{body:[{videoUrl:'https://youtu.be/aircAruvnKk'}]});
  assert.equal(empty.json.available,false);
  assert.equal(wf.connections['Captions Available?'].main[1][0].node,'Report Missing Captions');
  const [{json:prepared}] = run(wf,n,{body:[{videoUrl:'https://youtu.be/aircAruvnKk',
    transcriptText:'Example transcript.',transcript:[{start:12.7,end:14.1,text:'Example transcript.'}],title:'Sample'}]});
  const name='Prepare OpenAI Request';
  const [{json:request}]=run(wf,name,prepared);
  assert.equal(request.request.store,false);
  assert.deepEqual(request.reference.stamps,[12]);
  assert.match(request.request.input,/Example transcript/);
  const [{json:result}]=run(wf,'Add YouTube Citation Links',response({summary:'Summary',
    points:[{text:'Example',segment_index:0},{text:'Fallback',segment_index:9}]}),{[name]:request});
  assert.equal(result.points[0].source,'https://www.youtube.com/watch?v=aircAruvnKk&t=12s');
  assert.equal(result.points[1].source,'https://www.youtube.com/watch?v=aircAruvnKk');
  assert.throws(()=>run(wf,'Add YouTube Citation Links',{status:'incomplete'},{[name]:request}),/incomplete/);
});

test('comment responses keep source links, omit author fields and count missing labels',()=>{
  const wf=workflows['youtube-comment-sentiment'];
  const n='Sample Comment Text';
  const [{json:prepared}]=run(wf,n,{body:[
    {comment:'Positive fixture',author:'PRIVATE_TEST_MARKER',commentUrl:'https://www.youtube.com/watch?v=aircAruvnKk&lc=example'},
    {comment:'Unclear context here',videoId:'aircAruvnKk'},
  ]});
  assert.equal(run(wf,n,{body:[]})[0].json.available,false);
  const name='Prepare OpenAI Request';
  const [{json:request}]=run(wf,name,prepared);
  assert.ok(!request.request.input.includes('PRIVATE_TEST_MARKER'));
  const answer=response({labels:[{index:0,label:'positive'},{index:0,label:'negative'},{index:99,label:'mixed'}]});
  const [{json:result}]=run(wf,'Count Labels and Keep Source Links',answer,{[name]:request});
  assert.deepEqual(result.counts,{positive:1,neutral:0,mixed:0,negative:0,unknown:1});
  assert.match(result.comments[0].source,/lc=example/);
  assert.equal(result.sample_size,2);
});
