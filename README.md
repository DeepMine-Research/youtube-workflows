# Preternix YouTube Workflows

Collect public YouTube videos, channels, captions and comments with [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) and the rest of the Preternix YouTube Actors. Import a workflow, call an Actor from an MCP client, or turn an exported dataset into documents with YouTube citations. You need an Apify account to run Actors. Public YouTube sources do not require a YouTube login or YouTube Data API key.

## Copy-paste quickstart

<!-- price-sync: actor=deepmine/youtube-scraper -->
**Price, checked December 15, 2026:** [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) costs $0.25 on Free and $0.19 on Business per 1,000 videos, with no start fee.

Each snippet runs it by its permanent Actor ID, `5VwXmeTWZgeo0fxXf`, which stays the same even if the Actor is renamed. `maxTotalChargeUsd` stops the run at $0.05, well above what this small test costs.

Copy your `APIFY_TOKEN` from the [Apify integrations settings](https://console.apify.com/settings/integrations) first.

**Python** (`pip install "apify-client>=3"`)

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
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

**Node.js or TypeScript** (`npm install apify-client`, save as `quickstart.mjs` or `quickstart.ts`)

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

Ready inputs in [examples/presets](examples/presets), each checked against the Actor's input schema on December 15, 2026:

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

USD per 1,000 delivered results or billed seconds, as shown. These are the live rates checked December 1, 2026, grouped by plan. All 17 have a $0 start fee. Check the listing's **Pricing** tab for current rates. A no-caption entry is free on the four caption tools. Video and audio downloads have a 60-second minimum per saved file; only download material you have permission to save.

| Actor | Per 1,000 | Free | Starter | Scale | Business |
|---|---|---:|---:|---:|---:|
| [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) | videos | $0.25 | $0.25 | $0.22 | $0.19 |
| [YouTube Audio Downloader](https://apify.com/deepmine/youtube-audio-downloader) | billed seconds, M4A audio | $0.075 | $0.075 | $0.075 | $0.075 |
| [YouTube Captions API](https://apify.com/deepmine/youtube-captions-api) | captioned videos | $0.49 | $0.39 | $0.35 | $0.29 |
| [YouTube Channel Email Scraper](https://apify.com/deepmine/youtube-channel-email-scraper) | channels with public email | $2.99 | $2.49 | $1.99 | $1.69 |
| [YouTube Channel Scraper](https://apify.com/deepmine/youtube-channel-scraper) | videos | $0.25 | $0.25 | $0.22 | $0.19 |
| [YouTube Channel Search Scraper](https://apify.com/deepmine/youtube-channel-search-scraper) | channels | $0.15 | $0.15 | $0.12 | $0.10 |
| [YouTube Comments Scraper](https://apify.com/deepmine/youtube-comments-scraper) | comments/replies | $0.22 | $0.18 | $0.16 | $0.14 |
| [YouTube Search Scraper](https://apify.com/deepmine/youtube-search-scraper) | search results | $0.24 | $0.20 | $0.17 | $0.15 |
| [YouTube Search Scraper](https://apify.com/deepmine/youtube-search-scraper) (optional add-on) | full details, added to result price | $0.10 | $0.10 | $0.10 | $0.10 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, ≤480p MP4 | $0.133 | $0.133 | $0.133 | $0.133 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, 720p MP4 | $0.266 | $0.266 | $0.266 | $0.266 |
| [YouTube Shorts Downloader](https://apify.com/deepmine/youtube-shorts-downloader) | billed seconds, M4A audio | $0.075 | $0.075 | $0.075 | $0.075 |
| [YouTube Shorts Scraper](https://apify.com/deepmine/youtube-shorts-scraper) | Shorts | $1.99 | $1.49 | $1.29 | $1.19 |
| [YouTube Similar Channels Finder](https://apify.com/deepmine/youtube-similar-channels) | matched channels | $5.99 | $4.99 | $3.99 | $2.99 |
| [YouTube Transcript API](https://apify.com/deepmine/youtube-transcript-scraper) | captioned videos | $0.49 | $0.39 | $0.35 | $0.29 |
| [YouTube Video Details Scraper](https://apify.com/deepmine/youtube-video-details-scraper) | videos | $0.25 | $0.25 | $0.22 | $0.19 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, ≤480p MP4 | $0.10 | $0.0917 | $0.0833 | $0.0667 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, 720p MP4 | $0.20 | $0.1833 | $0.1667 | $0.1333 |
| [YouTube Video Downloader](https://apify.com/deepmine/youtube-video-downloader) | billed seconds, M4A audio | $0.055 | $0.05 | $0.045 | $0.0367 |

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
