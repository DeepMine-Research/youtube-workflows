"""Convert local JSON or Markdown files into cited documents without network calls."""
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ID = re.compile(r"[\w-]{11}", re.ASCII)
LINK = re.compile(r'https://[^\s<>()\]"\x27]+')
HANDLE = re.compile(r"/(?:@[\w.%-]+|channel/UC[\w-]{22}|(?:c|user)/[\w.%-]+)", re.ASCII)
COMMENT = re.compile(r"[\w.-]{1,180}", re.ASCII)
PLAYLIST = re.compile(r"[\w-]{1,120}", re.ASCII)
LANGUAGE = re.compile(r"[\w-]{1,32}", re.ASCII)
HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"}


@dataclass(frozen=True)
class SourceDocument:
    id: str
    text: str
    metadata: dict


def source_url(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        url = urlsplit(value)
    except ValueError:
        return None
    if url.scheme != "https" or url.netloc.casefold() not in HOSTS:
        return None
    query = parse_qs(url.query)
    path = url.path.rstrip("/")
    video_id = ""
    if url.netloc.casefold() == "youtu.be":
        video_id = path.removeprefix("/")
    elif path == "/watch":
        video_id = query.get("v", [""])[0]
    elif path.startswith(("/shorts/", "/live/", "/embed/")):
        video_id = path.rsplit("/", 1)[-1]
    if ID.fullmatch(video_id):
        link = "https://www.youtube.com/watch?v=" + video_id
        comment_id = query.get("lc", [""])[0]
        return link + ("&lc=" + comment_id if COMMENT.fullmatch(comment_id) else "")
    if HANDLE.fullmatch(path):
        return "https://www.youtube.com" + path
    if path == "/playlist" and PLAYLIST.fullmatch(query.get("list", [""])[0]):
        return "https://www.youtube.com/playlist?list=" + query["list"][0]
    return None


def first_text(*values):
    return next((s.strip() for s in values if isinstance(s, str) and s.strip()), "")


def from_rows(rows):
    if isinstance(rows, dict):
        rows = rows.get("documents", rows.get("items"))
    if not isinstance(rows, list):
        raise ValueError("Expected an array of YouTube rows or an items/documents array.")
    unique = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("YouTube rows must be objects.")
        meta = row.get("ragMetadata")
        if not isinstance(meta, dict):
            meta = {}
        files = row.get("fileStorage") or row.get("chargedSeconds") is not None
        video_id = first_text(row.get("videoId"), row.get("id"))
        vid_url = "https://www.youtube.com/watch?v=" + video_id if ID.fullmatch(video_id) else None
        url = next((link for v in (row.get("commentUrl"), row.get("source"), meta.get("url"), row.get("videoUrl"),
                                  row.get("url"), row.get("channelUrl"), row.get("playlistUrl"), vid_url)
                    if (link := source_url(v))), None)
        if not url:
            continue
        title = first_text(row.get("title"), meta.get("title"), row.get("channelName"))
        text = first_text(row.get("ragMarkdown"), row.get("page_content"), row.get("transcriptText"),
                          row.get("comment"), row.get("text"), row.get("description"))
        # Flagship/channel rows can have a nested subtitle array. Plain text is grouped by language.
        subs = row.get("subtitles")
        if not text and isinstance(subs, list):
            text = "\n".join(line for x in subs if isinstance(x, dict)
                             if (line := first_text(x.get("text"), x.get("plainText"))))
        if not text:
            text = title
        if files and title and not row.get("ragMarkdown"):
            # Cite the originating video; don't index expiring storage URLs.
            body = f"{title}\n\nFormat: {row.get('format', '')}\nDuration: {row.get('duration', '')}"
        else:
            body = text
        if not body:
            continue
        lang = first_text(row.get("languageCode"), meta.get("languageCode"), row.get("language"))
        lang = lang if LANGUAGE.fullmatch(lang) else ""
        comment = first_text(row.get("cid"), row.get("commentId")) if row.get("comment") else ""
        source_key = url + ("\ncomment:" + comment if comment and "&lc=" not in url else "") + "\n" + lang
        if files:
            source_key += "\nfile:" + first_text(row.get("format"))
        row_chunk = first_text(row.get("ragChunkId"))
        if row_chunk:
            source_key += "\n" + row_chunk
        elif row.get("comment") and not comment and "&lc=" not in url:
            source_key += "\n" + hashlib.sha256(body.encode()).hexdigest()
        uid = hashlib.sha256(source_key.encode()).hexdigest()[:24]
        metadata = {"source": url, "title": title}
        if lang:
            metadata["language"] = lang
        date = first_text(row.get("publishedAt"), row.get("date"), row.get("published_at"))
        if date:
            metadata["published_at"] = date
        unique[uid] = SourceDocument(uid, body, metadata)
    return list(unique.values())


def load(path):
    path = Path(path)
    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return from_rows(json.loads(raw))
    if path.suffix.lower() != ".md":
        raise ValueError("Supply a .json dataset export or a .md document with a YouTube source.")
    # A Markdown file represents one source. An explicit Source line takes priority.
    match = re.search(r"(?im)^Source:\s*(.+)$", raw)
    found = [u for v in LINK.findall(match.group(1) if match else raw)
             if (u := source_url(v.rstrip(".,!")))]
    if not found or len(set(found)) != 1:
        raise ValueError("Markdown needs one unambiguous YouTube source. Add a Source: URL line.")
    heading = re.search(r"(?m)^#\s+(.+)$", raw)
    return from_rows([{"source": found[0], "title": heading.group(1) if heading else "", "ragMarkdown": raw}])
