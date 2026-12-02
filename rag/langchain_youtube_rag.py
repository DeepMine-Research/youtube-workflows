"""Adapt a YouTube JSON export or cited Markdown file to LangChain documents."""
import argparse
import json

from youtube_documents import load


def load_documents(path):
    from langchain_core.documents import Document

    return [Document(id=d.id, page_content=d.text, metadata=d.metadata) for d in load(path)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    docs = load_documents(parser.parse_args().path)
    print(json.dumps([doc.model_dump() for doc in docs], indent=2))
