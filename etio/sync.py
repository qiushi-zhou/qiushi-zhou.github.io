#!/usr/bin/env python3
"""
Sync all editable copy from etio/content.md into etio/index.html.
Usage:
    python3 etio/sync.py
"""
import html as html_lib
import os
import re

DIR = os.path.dirname(os.path.abspath(__file__))
MD_PATH = os.path.join(DIR, "content.md")
HTML_PATH = os.path.join(DIR, "index.html")


def md_inline_to_html(text: str) -> str:
    BR_TOKEN = "__ETIO_BR_TOKEN__"
    text = re.sub(r"<br\s*/?>", BR_TOKEN, text.strip())
    text = html_lib.escape(text, quote=False)
    text = text.replace(BR_TOKEN, "<br />")

    def _link(m):
        label, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://")):
            return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
        return f'<a href="{url}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def parse_content_md(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()

    slots = {}
    current_key = None
    buf = []

    def flush():
        if current_key is not None:
            raw = "\n".join(buf).strip()
            slots[current_key] = md_inline_to_html(raw)

    for line in lines:
        m = re.match(r"^###\s+`([^`]+)`\s*$", line.strip())
        if m:
            flush()
            current_key = m.group(1)
            buf = []
        elif re.match(r"^##\s+|^---+$", line.strip()):
            flush()
            current_key = None
            buf = []
        elif current_key is not None:
            buf.append(line.rstrip("\n"))

    flush()
    return slots


def replace_slot(doc: str, key: str, rendered: str):
    open_pat = re.compile(
        r'<(?P<tag>[a-zA-Z0-9]+)\b[^>]*\bdata-slot="' + re.escape(key) + r'"[^>]*>',
        re.DOTALL,
    )
    m = open_pat.search(doc)
    if not m:
        return doc, False

    tag = m.group("tag")
    tag_pat = re.compile(rf'</?{re.escape(tag)}\b[^>]*>', re.DOTALL)
    depth = 1
    pos = m.end()
    close_start = None
    while depth > 0:
        tm = tag_pat.search(doc, pos)
        if not tm:
            return doc, False
        token = tm.group(0)
        if token.startswith(f"</{tag}"):
            depth -= 1
            if depth == 0:
                close_start = tm.start()
        elif not token.rstrip().endswith("/>"):
            depth += 1
        pos = tm.end()

    new_doc = doc[:m.end()] + rendered + doc[close_start:]
    return new_doc, True


def sync():
    slots = parse_content_md(MD_PATH)
    with open(HTML_PATH, encoding="utf-8") as f:
        doc = f.read()

    updated = 0
    missing = []

    for key, rendered in slots.items():
        if key == "hero.title.en":
            rendered = rendered.replace("&amp;", '<span class="title-amp">&amp;</span>')
        doc, found = replace_slot(doc, key, rendered)
        if not found:
            missing.append(key)
            continue
        updated += 1

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(doc)

    print(f"Synced {updated} slots from etio/content.md -> etio/index.html.")
    if missing:
        print("WARNING - slots in content.md not found in index.html:", missing)
        raise SystemExit(1)


if __name__ == "__main__":
    sync()
