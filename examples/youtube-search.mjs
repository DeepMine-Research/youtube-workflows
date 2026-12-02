import { readFile } from 'node:fs/promises';
import { setTimeout as wait } from 'node:timers/promises';

const input = JSON.parse(await readFile(new URL('./youtube-search.json', import.meta.url), 'utf8'));
const args = process.argv.slice(2);
if (args.length > 1 || (args.length && args[0] !== '--live')) {
  throw new Error('Usage: node examples/youtube-search.mjs [--live]');
}

async function collect(token) {
  if (!token) throw new Error('Set APIFY_TOKEN before starting a live run.');
  async function call(path, body) {
    const response = await fetch('https://api.apify.com/v2' + path, {
      method: body === undefined ? 'GET' : 'POST',
      headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: AbortSignal.timeout(20_000),
    });
    if (!response.ok) throw new Error('Apify returned HTTP ' + response.status);
    return response.json();
  }
  let {data: run} = await call('/acts/deepmine~youtube-scraper/runs?timeout=180&maxTotalChargeUsd=0.10', input);
  const runPath = '/actor-runs/' + encodeURIComponent(run.id);
  const deadline = performance.now() + 220_000;
  while (['READY', 'RUNNING', 'ABORTING', 'TIMING-OUT'].includes(run.status)) {
    if (performance.now() >= deadline) throw new Error('Check Apify Console for run ' + run.id);
    await wait(4_000);
    ({data: run} = await call(runPath));
  }
  if (run.status !== 'SUCCEEDED' || !run.defaultDatasetId) {
    throw new Error('Run ' + run.id + ' ended with ' + run.status);
  }
  return call('/datasets/' + encodeURIComponent(run.defaultDatasetId) + '/items?clean=true&limit=50');
}

console.log(JSON.stringify(args.length ? await collect(process.env.APIFY_TOKEN) : input, null, 2));
