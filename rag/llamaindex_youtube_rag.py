"""Adapt a YouTube JSON export or cited Markdown file to LlamaIndex documents."""
import argparse
import json

from youtube_documents import load


def load_documents(path):
    from llama_index.core import Document

    return [Document(id_=d.id, text=d.text, metadata=d.metadata) for d in load(path)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    docs = load_documents(parser.parse_args().path)
    print(json.dumps([{"id": doc.id_, "text": doc.text, "metadata": doc.metadata} for doc in docs], indent=2))
