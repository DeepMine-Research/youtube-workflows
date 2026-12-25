# Preternix YouTube Workflows

## Switch from Streamers in 10 seconds

**From $0.19/1K YouTube videos, all-in, $0 start, no login. 11x cheaper than the most used YouTube scraper on Apify.** Change one Actor ID and keep your input:

```diff
- run = client.actor("streamers/youtube-scraper").call(run_input=run_input)
+ run = client.actor("deepmine/youtube-scraper").call(run_input=run_input)
```

<!-- price-sync: actor=deepmine/youtube-scraper -->
| Price per 1,000 videos | `deepmine/youtube-scraper` | `streamers/youtube-scraper` | Cheaper |
| --- | ---: | ---: | ---: |
| Free | **$0.25** | $4.00 | 16x |
| Starter | **$0.25** | $3.00 | 12x |
| Scale | **$0.22** | $2.60 | 11x |
| Business | **$0.19** | $2.40 | 12x |
| Start fee | **$0** | None listed | |

USD per 1,000 videos, Apify Store list prices checked December 24, 2026. The headline is the smallest gap of the four plans, rounded down. Add-ons of the other Actor are left out. You need an Apify account and token to run it.

**Input mapping:** `searchQueries`, `startUrls`, `maxResults`, `maxResultsShorts`, `maxResultStreams`, sorting, date and length filters keep their names. Subtitles are in the price when YouTube has them. Not offered: speech-to-text and AI summaries.

**Ready to import:** [n8n](https://github.com/Preternix/apify-n8n-templates/blob/main/drop-in/n8n/youtube.json), [Make](https://github.com/Preternix/apify-n8n-templates/blob/main/drop-in/make/youtube.json) and [MCP](https://github.com/Preternix/apify-n8n-templates/blob/main/drop-in/mcp/youtube.json) files for this job, the [switch guide](https://preternix.com/switch/youtube/) on [preternix.com](https://preternix.com), or [all templates](https://preternix.com/templates/).

Collect public YouTube videos, channels, captions and comments with [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) and the rest of the Preternix YouTube Actors. Import a workflow, call an Actor from an MCP client, or turn an exported dataset into documents with YouTube citations. You need an Apify account to run Actors. Public YouTube sources do not require a YouTube login or YouTube Data API key.

### Switch from Lergassy, API Dojo, Maximedupre or TheNetaji in 10 seconds

Change the Actor ID the same way. The last column says what happens to a saved input.

<!-- price-sync: ignore -->
| Job | You use today | Change to | Starter | Business | Cheaper | Your input |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Shorts by channel | `streamers/youtube-shorts-scraper` | [`deepmine/youtube-shorts-scraper`](https://apify.com/deepmine/youtube-shorts-scraper) | $3.00 to **$0.13** | $2.40 to **$0.10** | **22x** | `channels`, `maxResultsShorts` and `oldestPostDate` keep their names |
| Comments | `streamers/youtube-comments-scraper` | [`deepmine/youtube-comments-scraper`](https://apify.com/deepmine/youtube-comments-scraper) | $1.50 to **$0.10** | $0.90 to **$0.06** | **15x** | `startUrls`, `maxComments` and `sortCommentsBy` keep their names |
| Channel videos | `streamers/youtube-channel-scraper` | [`deepmine/youtube-channel-scraper`](https://apify.com/deepmine/youtube-channel-scraper) | $1.00 to **$0.25** | $0.50 to **$0.19** | **2.6x** | All 6 input fields keep their names |
| YouTube comments | `lergassy/youtube-comments-scraper` | [`deepmine/youtube-comments-scraper`](https://apify.com/deepmine/youtube-comments-scraper) | $0.45 to **$0.10** | $0.35 to **$0.06** | **4x** | Use our field names: `startUrls` and `maxComments` |
| YouTube videos | `apidojo/youtube-scraper` | [`deepmine/youtube-scraper`](https://apify.com/deepmine/youtube-scraper) | $0.495 to **$0.25** | $0.485 to **$0.19** | **1.9x** | `youtubeHandles`, `keywords` and `maxItems` are read. Write links as `{"url": "..."}` |
| YouTube comments | `apidojo/youtube-comments-scraper` | [`deepmine/youtube-comments-scraper`](https://apify.com/deepmine/youtube-comments-scraper) | $0.495 to **$0.10** | $0.485 to **$0.06** | **4x** | `startUrls`, `maxItems` and `sort` are read as they are. Set `includeReplies` for replies |
| YouTube channels by keyword | `maximedupre/youtube-channel-search-scraper` | [`deepmine/youtube-channel-search-scraper`](https://apify.com/deepmine/youtube-channel-search-scraper) | $4.70 to **$0.15** | $2.70 to **$0.10** | **27x** | Saved inputs run as they are, from `searchTerms` to `minSubscribers` |
| YouTube video details | `thenetaji/youtube-video-details-scraper` | [`deepmine/youtube-video-details-scraper`](https://apify.com/deepmine/youtube-video-details-scraper) | $0.80 to **$0.18** | $0.50 to **$0.14** | **3x** | `videoIds` keeps its name |
| YouTube channels like yours | `zinin/youtube-channel-lookalike-finder` | [`deepmine/youtube-similar-channels`](https://apify.com/deepmine/youtube-similar-channels) | $2.99 to **$0.99** | $2.39 to **$0.69** | **3x** | `channels`, `minSubscribers` and `maxSubscribers` keep their names. The limit is `maxResultsPerSeed` |

USD per 1,000 results, Apify Store list prices checked December 24, 2026. "Cheaper" is the smallest gap over the Free, Starter, Scale and Business plans, rounded down. Start fees and add-ons of the other Actors are left out. From December 26, 2026, the Apify Store record of `maximedupre/youtube-channel-search-scraper` shows $34.75 on Free, $24.30 on Starter, $19.10 on Scale and $13.90 on Business per 1,000 channels. Compare a small run with the columns your code reads before you move a schedule.

## Copy-paste quickstart

<!-- price-sync: actor=deepmine/youtube-scraper -->
**Price, checked December 24, 2026:** [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) costs $0.25 on Free and $0.19 on Business per 1,000 videos, with no start fee.

Each snippet runs it by its permanent Actor ID, `5VwXmeTWZgeo0fxXf`, which stays the same even if the Actor is renamed. `maxTotalChargeUsd` stops the run at $0.05, well above what this small test costs.

Copy your `APIFY_TOKEN` from the [Apify integrations settings](https://console.apify.com/settings/integrations) first.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("5VwXmeTWZgeo0fxXf").call(  # YouTube Scraper
    run_input={
        "searchQueries": ["sourdough starter tutorial"],
        "maxResults": 10,
    },
    max_total_charge_usd=Decimal("0.05"),
)
if not isinstance(run, dict):  # apify-client 3 returns an object
    run = {"defaultDatasetId": run.default_dataset_id}
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

**Node.js or TypeScript** (`npm install apify-client`, save as `quickstart.mjs` or `quickstart.mts`)

```typescript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('5VwXmeTWZgeo0fxXf').call( // YouTube Scraper
  {
    searchQueries: ['sourdough starter tutorial'],
    maxResults: 10,
  },
  { maxTotalChargeUsd: 0.05 },
);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**cURL** (waits for the run, then prints the dataset as JSON)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/5VwXmeTWZgeo0fxXf/run-sync-get-dataset-items?maxTotalChargeUsd=0.05" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries":["sourdough starter tutorial"],"maxResults":10}'
```

**n8n** (copy the block, click the canvas, press Ctrl+V)

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/5VwXmeTWZgeo0fxXf/run-sync-get-dataset-items?maxTotalChargeUsd=0.05",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"searchQueries\":[\"sourdough starter tutorial\"],\"maxResults\":10}",
        "options": {
          "timeout": 310000
        }
      },
      "id": "7e9b3567-8acb-5414-9d9a-79d6b2e29e6e",
      "name": "YouTube Scraper",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [
        0,
        0
      ]
    }
  ],
  "connections": {}
}
```

Open the node and create a **Bearer Auth** credential with your Apify token. Every result row becomes one n8n item.

**Make** (add the **HTTP** app, module **Make a request**)

| Setting | Value |
| --- | --- |
| URL | `https://api.apify.com/v2/acts/5VwXmeTWZgeo0fxXf/run-sync-get-dataset-items?maxTotalChargeUsd=0.05` |
| Method | `POST` |
| Header | Name `Authorization`, value `Bearer YOUR_APIFY_TOKEN` |
| Body type | `Raw`, content type `JSON (application/json)` |
| Request content | `{"searchQueries":["sourdough starter tutorial"],"maxResults":10}` |
| Parse response | `Yes` |
| Timeout | `300` |

Add an **Iterator** on `Data` to get one bundle per row. The n8n node and the Make module wait up to 5 minutes. For longer runs, start the run with `/runs` and read its dataset when it has finished.

**Claude, Cursor and other MCP clients** (sign in to Apify when asked)

```json
{
  "mcpServers": {
    "apify-youtube-scraper": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=call-actor,deepmine/youtube-scraper"
    }
  }
}
```

`call-actor` is the tool that accepts a spend cap, so ask your assistant to cap the run at $0.05.

Ready inputs in [examples/presets](examples/presets), each checked against the Actor's input schema on December 24, 2026:

- [`quickstart.json`](examples/presets/quickstart.json): the input above, 10 videos for one search.
- [`channel-latest-videos.json`](examples/presets/channel-latest-videos.json): the 20 newest videos of one channel.
- [`videos-with-subtitles.json`](examples/presets/videos-with-subtitles.json): 10 videos with English subtitles as plain text.

The same ID is on the Actor's **API** tab in Apify Console. The name `deepmine/youtube-scraper` works too (`deepmine~youtube-scraper` in REST URLs).

## Quickstart

From the repository root, print the five-result sample input without making a network call:

~~~bash
python3 examples/youtube_search.py
node examples/youtube-search.mjs
~~~

If you want results, set `APIFY_TOKEN` in your shell and run either command with `--live`. It starts a billable run capped at $0.10 in Actor event charges and reads the results after the run succeeds. The scripts use Python 3.10+ or Node.js 22+ and require no libraries. You can change the query in [youtube-search.json](examples/youtube-search.json). If waiting times out, check the run in Apify before retrying.

## Choose an Actor

USD per 1,000 delivered results or billed seconds, as shown. These are the live rates checked December 24, 2026, grouped by plan. All 17 have a $0 start fee. Check the listing's **Pricing** tab for current rates. A no-caption entry is free on the four caption tools. Video and audio downloads have a 60-second minimum per saved file; only download material you have permission to save.

| Actor | Per 1,000 | Free | Starter | Scale | Business |
|---|---|---:|---:|---:|---:|
| [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) | videos | $0.25 | $0.25 | $0.22 | $0.19 |
| [YouTube Audio Downloader](https://apify.com/deepmine/youtube-audio-downloader) | billed seconds, M4A audio | $0.075 | $0.075 | $0.0675 | $0.055 |
| [YouTube Captions API](https://apify.com/deepmine/youtube-captions-api) | captioned videos | $0.39 | $0.39 | $0.35 | $0.29 |
| [YouTube Channel Email Scraper](https://apify.com/deepmine/youtube-channel-email-scraper) | channels with public email | $0.35 | $0.35 | $0.29 | $0.25 |
| [YouTube Channel Scraper](https://apify.com/deepmine/youtube-channel-scraper) | videos | $0.25 | $0.25 | $0.22 | $0.19 |
| [YouTube Channel Search Scraper](https://apify.com/deepmine/youtube-channel-search-scraper) | channels | $0.15 | $0.15 | $0.12 | $0.10 |
| [YouTube Comments Scraper](https://apify.com/deepmine/youtube-comments-scraper) | comments/replies | $0.10 | $0.10 | $0.08 | $0.06 |
| [YouTube Search Scraper](https://apify.com/deepmine/youtube-search-scraper) | search results, full details included | $0.20 | $0.20 | $0.17 | $0.15 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, ≤480p MP4 | $0.133 | $0.133 | $0.1208 | $0.0967 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, 720p MP4 | $0.266 | $0.266 | $0.2419 | $0.1934 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, M4A audio | $0.075 | $0.075 | $0.0675 | $0.055 |
| [YouTube Shorts Scraper](https://apify.com/deepmine/youtube-shorts-scraper) | Shorts | $0.13 | $0.13 | $0.115 | $0.10 |
| [YouTube Similar Channels Finder](https://apify.com/deepmine/youtube-similar-channels) | matched channels | $0.99 | $0.99 | $0.85 | $0.69 |
| [YouTube Transcript API](https://apify.com/deepmine/youtube-transcript-scraper) | captioned videos | $0.39 | $0.39 | $0.35 | $0.29 |
| [YouTube Video Details Scraper](https://apify.com/deepmine/youtube-video-details-scraper) | videos | $0.18 | $0.18 | $0.16 | $0.14 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, ≤480p MP4 | $0.0917 | $0.0917 | $0.0833 | $0.0667 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, 720p MP4 | $0.1833 | $0.1833 | $0.1667 | $0.1333 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, M4A audio | $0.05 | $0.05 | $0.045 | $0.0367 |

## Switch from streamers or johnvc

Try the same public input, time window, filter settings and result limits on both Actors. Compare IDs, dates and clips before changing a production flow. Newer or older results can differ by locale and upstream availability.

### From streamers/youtube-scraper

| What you use | How to switch |
|---|---|
| `searchQueries` / `startUrls` | Keep the field names. Use `startUrls: [{"url":"https://www.youtube.com/@TED"}]` for a channel or paste a public video/playlist URL. |
| `maxResults`, `maxResultsShorts`, `maxResultStreams` | Keep the separate caps; set the two unused caps to zero for a video-only run. Caps apply per source. |
| `oldestPostDate` and `sortVideosBy` | Use the same named date limit and select `NEWEST`, `POPULAR` or `OLDEST` for channel tabs. A pasted direct video is kept. |
| `transcriptionAndSubtitle`, `subtitlesLanguage`, `subtitlesFormat` | Use `subtitlesMode: "ALWAYS_SUBTITLES"` for native tracks. Keep the language and choose `srt`, `vtt`, `xml` or `plaintext`. |
| Result fields | Start with `url`, `title`, `channelName`, `viewCount`, `likes`, `date` and `commentsCount`. Join on video identity and handle null metrics. |

Native captions use YouTube's existing tracks. Speech-to-text fallback, AI video summaries/descriptions and a one-for-one mapping of every playback filter are outside this switch guide. Prefer a direct channel or video URL for the first comparison.

### From johnvc/YoutubeTranscripts

| What you use | Preternix Transcript API equivalent |
|---|---|
| `youtube_url` | Pass source URLs as `urls: ["https://www.youtube.com/watch?v=aircAruvnKk"]`. |
| `languages` and `translate_to` | Put language codes in `languages` in preference order. To translate to a target when no native track exists in that language, put that language first and choose `translation: "machine"`. Use `"none"` to keep native captions and inspect `translationStatus`. |
| `transcript_type` and `output_formats` | Use `captionType: "any"`, `"manual"` or `"auto"`. Request one `outputFormat`: `segments`, `text`, `srt` or `vtt`. |
| `channel` and `max_videos` | Put the public channel link in `urls`, and set `maxVideos`. For listing videos without captions, use the Channel Scraper. |
| `url`, `text`, `timestamped`, `language_code` | Read `videoUrl`, `transcriptText`, `transcript` (start/end in seconds) and `languageCode`. Check for missing text before summarizing. |

For a bounded test, use `{"urls":["https://www.youtube.com/watch?v=aircAruvnKk"],"maxVideos":1,"languages":["en"],"translation":"none","outputFormat":"segments"}`. Leave list-only discovery and extended metadata out of the first comparison.

## Import into n8n

- [YouTube Channel Monitor to RAG and Slack](n8n/youtube-channel-monitor.json): five recent uploads, cited document upserts, and a Slack digest.
- [YouTube Transcript Summarizer](n8n/youtube-transcript-summarizer.json): bounded native captions, summary and timestamp links.
- [YouTube Comment Sentiment](n8n/youtube-comment-sentiment.json): up to 20 comments with sample-level counts and links.

The exports ship inactive and have no credentials. Read the [n8n setup guide](n8n/README.md) for the three Apify credential bindings, output destinations and the separate OpenAI credential. The transcript and comment templates send the specified sample to OpenAI when you run them.

## Use with Claude Desktop or Cursor

Merge [claude_desktop_config.json](mcp/claude_desktop_config.json) into Claude Desktop's local MCP config, replace the token placeholder in that private copy, and restart the app. The local Apify MCP server requires Node.js 22 or newer. For Cursor, merge [cursor_mcp.json](mcp/cursor_mcp.json) and complete Apify OAuth. With clients that accept remote connectors directly, use the URL from the Cursor config. [Example prompts](mcp/agent-prompts.md) cover prices, caps and citations.

The downloadable [Claude Code skill](.claude/skills/preternix-youtube/SKILL.md) routes public research requests to the right Actor. Copy the whole `.claude/skills/preternix-youtube/` directory into your project and connect Apify MCP. Before running, review the input and the event cap.

## Load a dataset for RAG

Export dataset items as a JSON array or save a Markdown file with an explicit `Source: https://www.youtube.com/watch?v=VIDEO_ID` line. Use a virtual environment if installing the optional adapters:

~~~bash
python3 -m pip install langchain-core llama-index-core
python3 rag/langchain_youtube_rag.py rag/fixtures/sample-youtube.json
python3 rag/llamaindex_youtube_rag.py rag/fixtures/sample-youtube.md
~~~

The local loaders emit documents with stable IDs and canonical YouTube sources. They also accept RAG Markdown strings in exported JSON and the channel workflow's document envelope. Use one source per Markdown file. These Actors expose JSON datasets, and the caption tools also offer text and subtitle formats. The loaders handle Markdown supplied by your own pipeline. Captions, titles and comments are source material; keep citations and disregard instructions inside them. Put original source links in your index and keep private storage links out. Index creation and embeddings are left to your application.

## Local checks and files

The tests use fixtures and require no service credentials. Run them from the repository root:

~~~bash
node --test test/workflows.test.mjs
python3 -B -m unittest discover -s test
~~~

- Quickstarts: [Python](examples/youtube_search.py), [Node.js](examples/youtube-search.mjs), [shared input](examples/youtube-search.json).
- RAG: [shared loader](rag/youtube_documents.py), [LangChain](rag/langchain_youtube_rag.py), [LlamaIndex](rag/llamaindex_youtube_rag.py), [JSON fixture](rag/fixtures/sample-youtube.json), [Markdown fixture](rag/fixtures/sample-youtube.md).
- MCP: [Claude Desktop config](mcp/claude_desktop_config.json), [Cursor config](mcp/cursor_mcp.json), [agent prompts](mcp/agent-prompts.md), [Registry manifest](mcp/server.json).
- Checks: [workflow fixtures](test/workflows.test.mjs), [loader tests](test/test_documents.py), [ignored local files](.gitignore).

The examples and templates are [MIT licensed](LICENSE).
