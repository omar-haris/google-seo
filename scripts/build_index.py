#!/usr/bin/env python3
"""Build the index of the mirrored source pages.

Usage:  build_index.py <skill-dir>
Reads   <skill-dir>/references/sources/<source>/**/*.md
Writes  <skill-dir>/references/sources/INDEX.md            one line per index file
        <skill-dir>/references/sources/index/<name>.md     one line per page: title, path, size
Run it after sync.py. Needs Python 3 only.
"""
import collections
import os
import re
import sys

SOURCES = {
    "google-search": "Google Search Central and Crawling docs (developers.google.com/search, /crawling)",
    "search-console-help": "Search Console Help (support.google.com/webmasters)",
    "google-help-other": "Other Google pages, local only: help pages the Search docs link to (Web Search help, Merchant Center...), How Search Works, blog.google posts, the rater guidelines text",
    "chrome": "Chrome for Developers: Lighthouse, CrUX, Modern Web Guidance (developer.chrome.com)",
    "web-dev": "web.dev: Core Web Vitals and pages the Search docs link to",
}


def group(source, rel):
    p = rel.split("/")
    if source == "google-search":
        if p[0] == "search" and len(p) > 2 and p[1] == "blog":
            return "blog-" + (p[2] if p[2].isdigit() else "authors") if len(p) > 3 else "blog-hub"
        if p[0] == "search" and len(p) > 2 and p[1] == "docs":
            area = p[2].replace(".md", "")
            if len(p) > 4 and p[3] == "structured-data":
                return "docs-structured-data"
            return "docs-" + area
        if p[0] == "crawling":
            return "crawling"
        if p[0] in ("webmaster-tools", "webmaster-tools.md"):
            return "search-console-api"
        return "search-" + (p[1].replace(".md", "") if len(p) > 1 else "hub")
    if source == "chrome":
        if "modern-web-guidance" in p:
            i = p.index("modern-web-guidance")
            return "chrome-mwg-" + (p[i + 2] if len(p) > i + 3 and p[i + 1] == "guides" else "about")
        return "chrome-" + (p[1].replace(".md", "") if len(p) > 1 else "other")
    return source


def main():
    root = os.path.join(sys.argv[1], "references", "sources")
    groups = collections.defaultdict(list)
    for source in SOURCES:
        base = os.path.join(root, source)
        for d, _, files in os.walk(base):
            for f in files:
                if not f.endswith(".md"):
                    continue
                fp = os.path.join(d, f)
                text = open(fp, errors="replace").read()
                title = (re.search(r"^# (.+)$", text, re.M) or [0, f])[1].strip()
                title = re.sub(r"\s*\|.*$", "", title).replace("|", "-")
                rel = os.path.relpath(fp, base)
                groups[(source, group(source, rel))].append((rel, title, len(text) // 4))
    os.makedirs(os.path.join(root, "index"), exist_ok=True)
    for f in os.listdir(os.path.join(root, "index")):
        os.remove(os.path.join(root, "index", f))
    lines = ["# Source pages index", "",
             "Every page below is a copy of the publisher's own page. Open an index file to find a page,",
             "or Grep `references/sources/` for a keyword. Sizes are approximate tokens.", ""]
    total = 0
    for source, desc in SOURCES.items():
        keys = sorted(k for k in groups if k[0] == source)
        if not keys:
            continue
        n = sum(len(groups[k]) for k in keys)
        total += n
        lines += [f"## {desc}", f"Folder: `references/sources/{source}/` ({n} pages)", ""]
        for k in keys:
            pages = sorted(groups[k])
            name = k[1] if k[1].startswith(source[:6]) or source == "google-search" else k[1]
            fn = f"{name}.md"
            with open(os.path.join(root, "index", fn), "w") as out:
                out.write(f"# {name} ({len(pages)} pages)\n\nPaths are under `references/sources/{source}/`.\n\n")
                for rel, title, tok in pages:
                    out.write(f"- {title} — `{rel}` (~{tok})\n")
            lines.append(f"- `index/{fn}` — {len(pages)} pages, ~{sum(p[2] for p in pages)} tokens")
        lines.append("")
    lines.insert(4, f"Total: {total} pages.")
    open(os.path.join(root, "INDEX.md"), "w").write("\n".join(lines) + "\n")
    print(f"indexed {total} pages in {len(groups)} index files")


if __name__ == "__main__":
    main()
