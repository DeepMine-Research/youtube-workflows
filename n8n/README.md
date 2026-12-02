# Import a YouTube workflow

Use an n8n version that supports the node versions in the export. Import one JSON at a time. Templates ship inactive and carry no credentials. Bind an Apify **HTTP Bearer Auth** credential in **Start Actor**, **Get Run Status**, and **Read Dataset**. The manual trigger starts a paid Apify run; the template sets a $0.10 Actor event cap and a 180-second Actor timeout. OpenAI, Slack and your RAG service have their own billing and controls.

## Channel monitor to RAG and Slack

Import [youtube-channel-monitor.json](youtube-channel-monitor.json). Edit **Set Channel and Destinations**: use your public channel URL, HTTPS ingestion URL, and Slack channel ID. Attach the RAG service's Bearer Auth credential in **Upsert Documents in RAG** and a Slack OAuth2 credential in **Send Slack Digest**. Invite the Slack app to the channel if required.

The ingestion endpoint must accept `POST {"documents":[{"id":"youtube:VIDEO_ID","source":"https://www.youtube.com/watch?v=VIDEO_ID","title":"...","published_at":"...","page_content":"..."}]}` and return a successful JSON response (for example, `{"ok":true}`). Upsert by `id`, keep `source` with each document, and escape content when displaying it. The flow posts to Slack after ingestion succeeds. It skips empty results. It checks up to five recent uploads daily at 09:00 UTC; consecutive Slack digests can contain the same videos. To run only by hand, disconnect the schedule before publishing.

## Transcript summarizer

Import [youtube-transcript-summarizer.json](youtube-transcript-summarizer.json). In **Start Actor**, replace `urls[0]` with your public video link. In **Call OpenAI Responses**, bind a separate OpenAI Bearer Auth credential. If changing the model in **Prepare OpenAI Request**, choose one that supports structured outputs. The template sends only a bounded caption excerpt and title to OpenAI and asks it not to store the response. Missing captions produce a status record without sending text to OpenAI. Read **Add YouTube Citation Links** for the summary and links. The excerpt flag indicates that not all caption text was passed through; always check the source before quoting.

## Comment sentiment

Import [youtube-comment-sentiment.json](youtube-comment-sentiment.json). Replace the video URL in **Start Actor**. Bind the OpenAI credential in **Call OpenAI Responses**. Up to 20 sampled top-level comments are sent as bounded text; author and vote fields are omitted. Read **Count Labels and Keep Source Links** for per-comment labels, links when available, and totals. Empty samples skip OpenAI. Treat mixed or unknown labels as such and use the output as a qualitative sample.
