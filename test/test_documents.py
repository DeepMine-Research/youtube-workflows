import sys
import unittest
from pathlib import Path

RAG = Path(__file__).resolve().parents[1] / "rag"
sys.path.insert(0, str(RAG))
from youtube_documents import from_rows, load, source_url


class LoaderTests(unittest.TestCase):
    def test_json_fixtures_keep_distinct_sources_and_dedup(self):
        docs = load(RAG / "fixtures/sample-youtube.json")
        self.assertEqual(len(docs), 3)
        self.assertEqual(len({d.id for d in docs}), 3)
        self.assertEqual(docs[0].metadata["language"], "en")
        self.assertEqual(docs[0].metadata["source"], "https://www.youtube.com/watch?v=aircAruvnKk")
        self.assertTrue(docs[1].metadata["source"].endswith("&lc=example123"))
        self.assertIn("Marked-up excerpt", docs[2].text)

    def test_markdown_source(self):
        [doc] = load(RAG / "fixtures/sample-youtube.md")
        self.assertIn("illustrative text", doc.text)
        self.assertEqual(doc.metadata["source"], "https://www.youtube.com/watch?v=aircAruvnKk")

    def test_channel_workflow_envelope_and_file_metadata(self):
        [doc] = from_rows({"documents": [{"id": "youtube:aircAruvnKk", "page_content": "one upload",
            "source": "https://youtu.be/aircAruvnKk", "title": "public clip", "published_at": "2026-12-01"}]})
        self.assertEqual(doc.text, "one upload")
        self.assertEqual(doc.metadata["published_at"], "2026-12-01")
        [file] = from_rows([{"title": "public clip", "videoId": "aircAruvnKk", "format": "audio",
            "fileStorage": "kv", "fileUrl": "https://example.com/signed-secret"}])
        self.assertNotIn("signed-secret", file.text)
        self.assertEqual(file.metadata["source"], doc.metadata["source"])

    def test_reject_foreign_sources(self):
        self.assertIsNone(source_url("https://www.youtube.com.evil.com/watch?v=aircAruvnKk"))
        self.assertIsNone(source_url("https://www.youtube.com@evil.example/watch?v=aircAruvnKk"))
        self.assertEqual(from_rows([{"title":"uncited","url":"https://example.org/"}]),[])
        with self.assertRaises(ValueError):
            from_rows({"bad": None})
