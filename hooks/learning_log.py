"""Generate the homepage summary and order dated DAY entries at build time."""
from html import escape
from pathlib import Path
import re

LOG = "projects/ai-security-lab.md"
MARKER = "<!-- latest-ai-security-lab -->"
HEADING = re.compile(
    r"^### (\d{4}-\d{2}-\d{2})\s*·\s*DAY\s+(\d+)\s+(.+)$", re.M
)


def on_page_markdown(markdown, *, page, config, **kwargs):
    path = page.file.src_uri
    if path not in ("index.md", LOG):
        return markdown

    source = (Path(config["docs_dir"]) / LOG).read_text(encoding="utf-8")
    if path == LOG:
        source = markdown
    entries = list(HEADING.finditer(source))
    if not entries:
        raise ValueError(f"Expected dated DAY headings in {LOG}")

    def key(match):
        return match[1], int(match[2])

    if path == "index.md":
        date, day, title = max(entries, key=key).groups()
        _, month, dom = map(int, date.split("-"))
        title = re.sub(r"\s*\{[^{}]*\}\s*$", "", title).strip()
        summary = f"{month}월 {dom}일 · DAY {day} {title}"
        return markdown.replace(MARKER, escape(summary))

    # The learning log ends at the next H2 or end of file.
    stop = source.find("\n## ", entries[-1].end())
    if stop == -1:
        stop = len(source)
    ends = [entry.start() for entry in entries[1:]] + [stop]
    blocks = [(key(m), source[m.start():end].rstrip()) for m, end in zip(entries, ends)]
    ordered = "\n\n".join(block for _, block in sorted(blocks, reverse=True))
    return source[:entries[0].start()] + ordered + "\n" + source[stop:]
