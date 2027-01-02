#!/usr/bin/env python3
"""Generate llms-full.txt from the site's HTML pages.

Netlify runs this on every deploy (see netlify.toml), so the file always
matches the published pages. Run it locally with: python3 scripts/build-llms.py

Pages come from sitemap.xml. The title and summary come from llms.txt.
Only the text inside <main> is used; forms, scripts and navigation-only
blocks are left out.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "llms-full.txt"

SKIP_TAGS = {"form", "script", "style", "nav", "svg"}
SKIP_CLASSES = {"hidden", "print-only", "breadcrumb", "hero-actions", "cta"}
VOID_TAGS = {"img", "br", "input", "meta", "link", "hr"}
HEADINGS = {"h1": "##", "h2": "###", "h3": "####"}
TEXT_BLOCKS = {"p", "li", "dt", "dd", "figcaption", "blockquote", "h1", "h2", "h3"}
BLOCK_TAGS = {
    "div", "section", "article", "p", "li", "ul", "ol", "dl", "dt", "dd",
    "figure", "figcaption", "blockquote", "h1", "h2", "h3",
}


class MainText(HTMLParser):
    """Turn the contents of <main> into Markdown lines."""

    def __init__(self, page_url):
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.lines = []
        self.buffer = []
        self.stack = []  # open tags inside <main>
        self.in_main = False
        self.skip_depth = 0
        self.term = ""  # the <dt> waiting for its <dd>
        self.bold = ""  # text of the most recent <b> or <strong>
        self.in_bold = False
        self.link = None

    def handle_starttag(self, tag, attrs):
        if tag in VOID_TAGS:
            return
        attrs = dict(attrs)
        if tag == "main":
            self.in_main = True
            return
        if not self.in_main:
            return
        classes = set((attrs.get("class") or "").split())
        if self.skip_depth or tag in SKIP_TAGS or classes & SKIP_CLASSES:
            self.skip_depth += 1
            return
        if tag in BLOCK_TAGS:
            self.flush()
        if tag in {"b", "strong"}:
            self.bold = ""
            self.in_bold = True
        if tag == "a":
            href = attrs.get("href", "")
            self.link = None if href.startswith(("#", "mailto:")) else urljoin(self.page_url, href)
            self.buffer.append("[" if self.link else "")
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if tag == "main":
            self.flush()
            self.in_main = False
            return
        if not self.in_main:
            return
        if self.skip_depth:
            self.skip_depth -= 1
            return
        if tag in {"b", "strong"}:
            self.in_bold = False
        if tag == "a" and self.link:
            self.buffer.append(f"]({self.link})")
            self.link = None
        if tag in BLOCK_TAGS:
            self.flush()
        elif tag in {"b", "strong"}:
            # A bold lead at the start of a list item is a label for the rest.
            lead = self.block() == "li" and "".join(self.buffer).strip() == self.bold.strip()
            self.buffer.append(": " if lead else " ")
        elif tag == "span":
            # Sibling spans outside any text block are separate short labels.
            self.buffer.append(" " if self.block() else " | ")
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.in_main and not self.skip_depth:
            self.buffer.append(data)
            if self.in_bold:
                self.bold += data

    def block(self):
        """The nearest open text block, ignoring layout containers."""
        return next((t for t in reversed(self.stack) if t in TEXT_BLOCKS), "")

    def flush(self):
        text = " ".join("".join(self.buffer).split())
        text = re.sub(r"\s+([.,:;?!)])", r"\1", text).replace("[ ", "[")
        text = text.removesuffix(" |")
        self.buffer = []
        if not text:
            return
        block = self.block()
        is_item = block in {"li", "dd"}
        if not is_item and block != "dt" and self.lines and self.lines[-1].startswith("- "):
            self.lines.append("")
        if block in HEADINGS:
            self.lines += [f"{HEADINGS[block]} {text}", ""]
        elif block == "dt":
            self.term = text
        elif block == "dd":
            self.lines.append(f"- {self.term}: {text}")
            self.term = ""
        elif block == "li":
            self.lines.append(f"- {text}")
        elif "blockquote" in self.stack:
            self.lines += [f"> {text}", ""]
        else:
            self.lines += [text, ""]


def pages():
    """Yield (url, file) for every page in the sitemap."""
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for url in re.findall(r"<loc>\s*(.*?)\s*</loc>", sitemap):
        path = urlparse(url).path.strip("/")
        file = ROOT / (f"{path}.html" if path else "index.html")
        if not file.is_file():
            sys.exit(f"build-llms: sitemap lists {url} but {file.name} does not exist")
        yield url, file


def summary():
    """Return the title and summary block that open llms.txt."""
    kept = []
    for line in (ROOT / "llms.txt").read_text(encoding="utf-8").splitlines():
        if kept and not line.startswith(("#", ">")) and line.strip():
            break
        kept.append(line)
    text = "\n".join(kept).strip()
    if not text.startswith("# ") or "\n> " not in text:
        sys.exit("build-llms: llms.txt must open with a '# title' and a '> summary'")
    return text


def main():
    parts = [
        summary(),
        "",
        "This file is the full text of the pages listed in https://knightrider.com/sitemap.xml, "
        "generated from the published HTML on each deploy.",
        "",
    ]
    for url, file in pages():
        html = file.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", html, re.S)
        parser = MainText(url)
        parser.feed(html)
        if not parser.lines:
            sys.exit(f"build-llms: no text found inside <main> in {file.name}")
        name = " ".join(title.group(1).split()) if title else file.stem
        parts += ["---", "", f"# {name}", "", f"Source: {url}", ""] + parser.lines
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(parts)).strip() + "\n"
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"build-llms: wrote {OUTPUT.name} ({len(text):,} characters, {len(list(pages()))} pages)")


if __name__ == "__main__":
    main()
