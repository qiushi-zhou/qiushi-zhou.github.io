#!/usr/bin/env python3
"""
Sync all editable copy from group/content.md into group/index.html.
Usage:
    python3 group/sync.py
"""
import html as html_lib
import os
import re

DIR = os.path.dirname(os.path.abspath(__file__))
MD_PATH = os.path.join(DIR, "content.md")
HTML_PATH = os.path.join(DIR, "index.html")


def md_inline_to_html(text: str) -> str:
    """Convert inline Markdown (**bold**, *italic*, [label](url), <br />) safely to HTML."""
    # Temporarily protect explicit <br /> tags
    BR_TOKEN = "__ETIO_BR_TOKEN__"
    text = re.sub(r"<br\s*/?>", BR_TOKEN, text.strip())

    # Escape raw HTML characters (&, <, >)
    text = html_lib.escape(text, quote=False)

    # Restore <br />
    text = text.replace(BR_TOKEN, "<br />")

    # Convert Markdown links [label](url)
    def _link(m):
        label, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://")):
            return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
        return f'<a href="{url}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link, text)

    # Bold **...** then italic *...*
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


def sync():
    slots = parse_content_md(MD_PATH)
    with open(HTML_PATH, encoding="utf-8") as f:
        doc = f.read()

    updated = 0
    missing = []

    for key, rendered in slots.items():
        # Match <tag ... data-slot="key" ...>...</tag> (non-greedy, single-level tag)
        pattern = re.compile(
            r'(<(?P<tag>[a-zA-Z0-9]+)\b[^>]*\bdata-slot="'
            + re.escape(key)
            + r'"[^>]*>)(.*?)(</(?P=tag)>)',
            re.DOTALL,
        )
        if not pattern.search(doc):
            missing.append(key)
            continue
        doc = pattern.sub(lambda m: f"{m.group(1)}{rendered}{m.group(4)}", doc, count=1)
        updated += 1

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(doc)

    print(f"Synced {updated} slots from group/content.md -> group/index.html.")
    if missing:
        print("WARNING - slots in content.md not found in index.html:", missing)
        raise SystemExit(1)


if __name__ == "__main__":
    sync()
