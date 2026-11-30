import re
from datetime import datetime
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT_DIR / "docs"
OUT_FILE = DOCS_DIR / "index.md"

EXCLUDED = {
    "index.md",
    "about.md",
    "projects/index.md",
    "archive/index.md",
}

CALENDAR_SVG = (
    '<svg class="post-date__icon" viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M19 4h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20a2 2 0 0 0 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V10h14v10zm0-12H5V6h14v2z"/>'
    '</svg>'
)

DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


def parse_date_key(raw_val):
    if not raw_val:
        return None
    m = DATE_RE.search(str(raw_val))
    if not m:
        return None
    s = m.group(1)
    try:
        dt = datetime.strptime(s, "%Y-%m-%d")
        return (dt.toordinal(), dt.strftime("%b %d, %Y"))
    except ValueError:
        return None


def extract_frontmatter_and_body(raw_text):
    fm = {}
    body = raw_text.replace("\r\n", "\n")
    if body.startswith("---\n"):
        parts = re.split(r"^---\s*\n", body, maxsplit=2, flags=re.MULTILINE)
        if len(parts) == 3:
            fm_text, body = parts[1], parts[2]
            for line in fm_text.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip().lower()] = v.strip().strip('"').strip("'")
    return fm, body.strip()


def parse_tags(fm_dict, top_folder):
    tags = []
    raw_tags = fm_dict.get("tags") or fm_dict.get("categories") or ""
    if raw_tags:
        cleaned = raw_tags.strip("[]")
        for part in re.split(r"[,\s]+", cleaned):
            t = part.strip("`'\"#")
            if t and t not in tags:
                tags.append(t)
    default_tag = {
        "projects": "Projects",
        "archive": "Archive",
        "notes": "Notes",
    }.get(top_folder, top_folder.capitalize())
    if not tags:
        tags.append(default_tag)
    return tags[:3]


def convert_inline_emphasis_to_html(text):
    s = text
    s = re.sub(r"\*\*([^*\n]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"__([^_\n]+?)__", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*\n]+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"(?<![A-Za-z0-9_])_([^_\n]+?)_(?![A-Za-z0-9_])", r"<em>\1</em>", s)
    return s


def strip_for_title(text):
    s = re.sub(r"`([^`]+)`", r"\1", text)
    s = re.sub(r"!\[([^\]]*)\]\([^\)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", s)
    s = convert_inline_emphasis_to_html(s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\*+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def strip_leading_date_block(html_or_md):
    s = html_or_md.strip()
    # 1) HTML 형태: <strong>Date:</strong> 2024-12-03 / <b>Date:</b> 2024-12-03 제거
    s = re.sub(
        r"^\s*<(?:strong|b|em|i|span)[^>]*>\s*date\s*:?\s*</(?:strong|b|em|i|span)>\s*:?\s*\d{4}-\d{2}-\d{2}\s*",
        "",
        s,
        flags=re.IGNORECASE,
    ).strip()
    # 2) 마크다운/평문 형태: **Date:** 2024-12-03 / Date: 2024-12-03 / 2024-12-03 제거
    s = re.sub(
        r"^\s*(?:\*{1,2}|_{1,2})?\s*date\s*(?:\*{1,2}|_{1,2})?\s*:\s*\d{4}-\d{2}-\d{2}\s*",
        "",
        s,
        flags=re.IGNORECASE,
    ).strip()
    s = re.sub(r"^\s*\d{4}-\d{2}-\d{2}\b[\s:·•\-–—]*", "", s).strip()
    return s


def build_formatted_excerpt(body, title="", max_visible_chars=215):
    # 줄 단위로 Date: YYYY-MM-DD 먼저 제거
    lines = []
    for line in body.splitlines():
        plain_line = re.sub(r"[*_`<>]", "", line).strip()
        if re.match(r"^date\s*:\s*\d{4}-\d{2}-\d{2}\b", plain_line, flags=re.IGNORECASE):
            continue
        lines.append(line)
    s = "\n".join(lines)

    s = re.sub(r"```.*?```", " ", s, flags=re.DOTALL)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.DOTALL)
    s = re.sub(r"!\[[^\]]*\]\([^\)]*\)", " ", s)
    s = re.sub(r"<img\b[^>]*>", " ", s, flags=re.IGNORECASE)
    s = re.sub(r"^#+\s+.*$", " ", s, flags=re.MULTILINE)
    s = re.sub(r"(?m)^\s*\|?[\s:-]+\|[\s|:-]*$", " ", s)
    s = re.sub(r"(?m)^\s*\[[^\]]+\]:\s*\S+.*$", " ", s)
    s = re.sub(r"(?m)^\s*(?:-{3,}|\*{3,}|_{3,})\s*$", " ", s)
    s = re.sub(r"(?m)^[ \t]*[-*][ \t]+", " ", s)
    s = re.sub(r"\s+-{2,}\s+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()

    s = strip_leading_date_block(s)
    if title and strip_for_title(s).startswith(title):
        s = re.sub(r"^#?\s*" + re.escape(title) + r"\s*", "", s, count=1).strip()
        s = strip_leading_date_block(s)

    def expand_link(m):
        inner_html = convert_inline_emphasis_to_html(m.group(1))
        return f'<a href="{m.group(2)}">{inner_html}</a>'

    def expand_ref_link(m):
        inner_html = convert_inline_emphasis_to_html(m.group(1))
        return f"<span>{inner_html}</span>"

    s = re.sub(r"\[([^\]]+)\]\(([^\)\s]+)\)", expand_link, s)
    s = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", expand_ref_link, s)

    s = convert_inline_emphasis_to_html(s)
    s = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", s)
    s = re.sub(r"<(?!/?(?:sub|sup|kbd|mark|span|strong|em|b|i|a|code)\b)[^>]+>", " ", s, flags=re.IGNORECASE)
    s = re.sub(r"\*+", "", s)
    s = strip_leading_date_block(s)

    token_re = re.compile(r"(<[^>]+>|\$[^$\n]+?\$|&[a-zA-Z0-9#]+;|\s+|.)")
    out = []
    open_tags = []
    visible = 0
    truncated = False

    for m in token_re.finditer(s):
        tok = m.group(0)
        if tok.startswith("<") and tok.endswith(">"):
            tag_m = re.match(r"^<\s*(/?)\s*([a-zA-Z0-9]+)\b[^>]*>$", tok)
            if tag_m:
                is_close, tname = bool(tag_m.group(1)), tag_m.group(2).lower()
                if not is_close and tname not in {"br", "hr", "img"}:
                    open_tags.append(tname)
                elif is_close and tname in open_tags:
                    idx_t = len(open_tags) - 1 - open_tags[::-1].index(tname)
                    del open_tags[idx_t]
            out.append(tok)
            continue

        if tok.startswith("$") and tok.endswith("$"):
            plain_len = max(1, len(tok.strip("$")))
            if visible + plain_len > max_visible_chars and visible > 0:
                truncated = True
                break
            out.append(tok)
            visible += plain_len
            continue

        if tok.isspace():
            if visible >= max_visible_chars:
                truncated = True
                break
            out.append(" ")
            continue

        if visible >= max_visible_chars:
            truncated = True
            break
        out.append(tok)
        visible += 1

    for tname in reversed(open_tags):
        out.append(f"</{tname}>")

    result = re.sub(r"\s+", " ", "".join(out)).strip()
    result = re.sub(r"<([a-zA-Z0-9]+)[^>]*>\s*</\1>", "", result)
    result = strip_leading_date_block(result)
    if truncated:
        result += "..."
    return result


def main():
    items = []
    for md_path in sorted(DOCS_DIR.rglob("*.md")):
        rel = md_path.relative_to(DOCS_DIR).as_posix()
        if rel in EXCLUDED or rel.startswith("stylesheets/"):
            continue

        raw = md_path.read_text(encoding="utf-8", errors="ignore")
        fm, body = extract_frontmatter_and_body(raw)

        title_match = re.search(r"^#\s+(.+)$", body, flags=re.MULTILINE)
        raw_title = (
            title_match.group(1).strip()
            if title_match
            else fm.get("title") or md_path.stem.replace("-", " ").replace("_", " ")
        )
        title = strip_for_title(raw_title) or raw_title

        body_date_match = re.search(r"(?im)^\s*\*?\*?date\*?\*?\s*:\s*(\d{4}-\d{2}-\d{2})\b", body)
        date_info = (
            parse_date_key(fm.get("date"))
            or parse_date_key(body_date_match.group(1) if body_date_match else None)
            or parse_date_key(md_path.name)
        )

        cleaned_body = re.sub(r"^#\s+.+$", " ", body, count=1, flags=re.MULTILINE)
        excerpt = build_formatted_excerpt(cleaned_body, title=title, max_visible_chars=215)

        top_folder = rel.split("/")[0] if "/" in rel else "Notes"
        tags = parse_tags(fm, top_folder)

        if md_path.name == "index.md" and "/" in rel:
            url_path = rel[:-8]
        else:
            url_path = rel[:-3] + "/"

        ordinal = date_info[0] if date_info else 0
        date_label = date_info[1] if date_info else ""
        mtime = md_path.stat().st_mtime

        items.append((ordinal, mtime, title, excerpt or "정리 노트 포스트입니다.", url_path, tags, date_label))

    items.sort(key=lambda x: (x[0], x[1]), reverse=True)

    cards_html = []
    for _, _, title, excerpt, url_path, tags, date_label in items:
        tags_html = "".join(f'<span class="post-tag">{t}</span>' for t in tags)
        date_html = (
            f'<span class="post-date">{CALENDAR_SVG}<span>{date_label}</span></span>'
            if date_label
            else ""
        )
        cards_html.append(
            f"""<article class="post-item">
  <h3><a href="{url_path}">{title}</a></h3>
  <p>{excerpt}</p>
  <a class="post-readmore" href="{url_path}">Read more</a>
  <div class="post-meta">
    <div class="post-tags">{tags_html}</div>
    {date_html}
  </div>
</article>"""
        )

    pagination_block = """
<div id="angelo-pagination" class="angelo-pagination" aria-label="Post pagination"></div>

<script>
(function () {
  const PER_PAGE = 8;

  function initFeedPagination() {
    const feedMarker = document.querySelector(".angelo-home-feed");
    const pagerEl = document.getElementById("angelo-pagination");
    if (!feedMarker || !pagerEl) return;

    const container = feedMarker.parentElement;
    if (!container) return;

    const posts = Array.from(container.querySelectorAll("article.post-item"));
    if (posts.length <= PER_PAGE) {
      pagerEl.style.display = "none";
      return;
    }

    const totalPages = Math.ceil(posts.length / PER_PAGE);

    function getInitialPage() {
      const m = (window.location.hash || "").match(/page=(\d+)/);
      if (!m) return 1;
      const p = parseInt(m[1], 10);
      return p >= 1 && p <= totalPages ? p : 1;
    }

    let currentPage = getInitialPage();

    function render(page, shouldScroll) {
      currentPage = Math.max(1, Math.min(totalPages, page));
      const start = (currentPage - 1) * PER_PAGE;
      const end = start + PER_PAGE;

      posts.forEach(function (post, idx) {
        post.style.display = idx >= start && idx < end ? "" : "none";
      });

      const nextHash = currentPage === 1 ? "" : "#page=" + currentPage;
      if (window.location.hash !== nextHash) {
        history.replaceState(null, "", nextHash || window.location.pathname + window.location.search);
      }

      const buttons = [];

      const prevBtn = document.createElement("button");
      prevBtn.type = "button";
      prevBtn.className = "angelo-pagination__btn";
      prevBtn.textContent = "‹";
      prevBtn.disabled = currentPage === 1;
      prevBtn.setAttribute("aria-label", "이전 페이지");
      prevBtn.addEventListener("click", function () {
        render(currentPage - 1, true);
      });
      buttons.push(prevBtn);

      for (let p = 1; p <= totalPages; p++) {
        if (p === 1 || p === totalPages || Math.abs(p - currentPage) <= 1) {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "angelo-pagination__btn" + (p === currentPage ? " is-active" : "");
          btn.textContent = String(p);
          btn.setAttribute("aria-label", p + "페이지");
          if (p === currentPage) {
            btn.setAttribute("aria-current", "page");
          }
          btn.addEventListener("click", function () {
            render(p, true);
          });
          buttons.push(btn);
        } else if (
          (p === 2 && currentPage > 3) ||
          (p === totalPages - 1 && currentPage < totalPages - 2)
        ) {
          const dot = document.createElement("span");
          dot.className = "angelo-pagination__dot";
          dot.textContent = "·";
          buttons.push(dot);
        }
      }

      const nextBtn = document.createElement("button");
      nextBtn.type = "button";
      nextBtn.className = "angelo-pagination__btn";
      nextBtn.textContent = "›";
      nextBtn.disabled = currentPage === totalPages;
      nextBtn.setAttribute("aria-label", "다음 페이지");
      nextBtn.addEventListener("click", function () {
        render(currentPage + 1, true);
      });
      buttons.push(nextBtn);

      const summary = document.createElement("div");
      summary.className = "angelo-pagination__summary";
      summary.textContent =
        "Page " + currentPage + " of " + totalPages + " · Total " + posts.length + " posts";

      pagerEl.innerHTML = "";
      buttons.forEach(function (el) {
        pagerEl.appendChild(el);
      });
      pagerEl.appendChild(summary);

      if (shouldScroll) {
        container.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }

    window.addEventListener("hashchange", function () {
      render(getInitialPage(), false);
    });

    render(currentPage, false);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initFeedPagination);
  } else {
    initFeedPagination();
  }
})();
</script>
"""

    index_content = (
        '<div class="angelo-home-feed"></div>\n\n'
        + "\n\n".join(cards_html)
        + "\n"
        + pagination_block.strip()
        + "\n"
    )
    OUT_FILE.write_text(index_content, encoding="utf-8")
    print(f"Generated {OUT_FILE} with {len(cards_html)} posts.")


if __name__ == "__main__":
    main()
