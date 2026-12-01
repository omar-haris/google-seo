#!/usr/bin/env python3
"""Mirror Google's own Search and Crawling documentation as markdown.

Google serves every docs page as raw markdown at <page-url>.md.txt. This script
finds every page under the sections below (by following the links and the site
navigation of each page), downloads the markdown, and writes:

  <out>/pages/<url-path>.md     one file per Google page, verbatim
  <out>/manifest.json           url, title, section, bytes, tokens, sha, links
  <out>/missing.txt             pages found that have no markdown version

Usage:  sync.py <out-dir> [--host URL] [--scopes /a,/b] [--seeds file] [--no-follow]
                         [--no-md] [--query ?hl=en] [--slow] [--discover-only] [--max N]
Pages with no markdown version are converted from their HTML.
Needs Python 3 only (standard library).
"""
import concurrent.futures as cf
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

HOST = "https://developers.google.com"
SCOPES = ("/search", "/crawling")
MD_SUFFIX = ".md.txt"   # set to "" for hosts with no markdown endpoint (HTML is converted instead)
QUERY = ""              # e.g. "?hl=en"
SEEDS = [
    "/search", "/search/docs", "/search/docs/fundamentals/seo-starter-guide",
    "/search/docs/essentials", "/search/docs/crawling-indexing",
    "/search/docs/appearance", "/search/docs/appearance/structured-data/search-gallery",
    "/search/docs/monitor-debug", "/search/docs/specialty", "/search/docs/fundamentals",
    "/search/blog", "/search/updates", "/search/help", "/search/apis",
    "/search/news", "/search/events", "/search/case-studies", "/search/stories",
    "/crawling", "/crawling/docs",
]
SKIP_EXT = re.compile(r"\.(png|jpe?g|gif|svg|webp|pdf|zip|xml|json|txt|mp4|csv|ico|js|css)$", re.I)
UA = "Mozilla/5.0 (compatible; docs-mirror/1.0)"


def norm(href, base):
    href = html.unescape(href).strip()
    if href.startswith("//"):
        href = "https:" + href
    if href.startswith(HOST):
        href = href[len(HOST):]
    elif href.startswith("http") or href.startswith("mailto:") or href.startswith("#"):
        return None
    elif not href.startswith("/"):
        href = base.rsplit("/", 1)[0] + "/" + href
    href = href.split("#")[0].split("?")[0].rstrip("/")
    if href.endswith(".md.txt"):
        href = href[:-7]
    if not href or SKIP_EXT.search(href):
        return None
    if not any(href == s or href.startswith(s + "/") for s in SCOPES):
        return None
    if "/_" in href or "/static/" in href:
        return None
    return href


class _MD(__import__("html.parser").parser.HTMLParser):
    """Small HTML to markdown converter, used when a page has no markdown version."""
    SKIP = {"script", "style", "nav", "svg", "button", "form", "noscript", "devsite-feedback", "footer"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.o, self.skip, self.pre, self.href, self.lists = [], 0, 0, [], []

    def handle_starttag(self, t, a):
        a = dict(a)
        if t in self.SKIP:
            self.skip += 1
        if self.skip:
            return
        if re.fullmatch(r"h[1-6]", t):
            self.o.append("\n\n" + "#" * int(t[1]) + " ")
        elif t in ("p", "div", "section", "table", "dl"):
            self.o.append("\n\n")
        elif t in ("ul", "ol"):
            self.lists.append(t)
            self.o.append("\n")
        elif t == "li":
            self.o.append("\n" + "  " * (len(self.lists) - 1) + ("1. " if self.lists[-1:] == ["ol"] else "- "))
        elif t == "pre":
            self.pre += 1
            self.o.append("\n\n```\n")
        elif t == "code" and not self.pre:
            self.o.append("`")
        elif t in ("strong", "b"):
            self.o.append("**")
        elif t in ("em", "i"):
            self.o.append("*")
        elif t == "a":
            self.href.append(a.get("href", ""))
            self.o.append("[")
        elif t == "br":
            self.o.append("\n")
        elif t == "tr":
            self.o.append("\n| ")
        elif t == "img" and a.get("alt"):
            self.o.append(f"(image: {a['alt']})")
        elif t in ("dt",):
            self.o.append("\n\n**")
        elif t == "dd":
            self.o.append("\n: ")

    def handle_endtag(self, t):
        if t in self.SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if t == "pre":
            self.pre = max(0, self.pre - 1)
            self.o.append("\n```\n\n")
        elif t == "code" and not self.pre:
            self.o.append("`")
        elif t in ("strong", "b"):
            self.o.append("**")
        elif t in ("em", "i"):
            self.o.append("*")
        elif t == "a":
            h = self.href.pop() if self.href else ""
            self.o.append(f"]({h})" if h else "]")
        elif t in ("ul", "ol") and self.lists:
            self.lists.pop()
            self.o.append("\n")
        elif t in ("td", "th"):
            self.o.append(" | ")
        elif t == "dt":
            self.o.append("**")
        elif re.fullmatch(r"h[1-6]", t):
            self.o.append("\n\n")

    def handle_data(self, d):
        if not self.skip:
            self.o.append(d if self.pre else re.sub(r"\s+", " ", d))


def html_to_md(page):
    title = html.unescape((re.search(r"<title>([^<]*)", page) or [0, ""])[1]).split("|")[0].split(" - ")[0].strip()
    start = -1
    for m in ('class="devsite-article-body', "<article", 'class="cc"', 'role="main"', "<main"):
        start = page.find(m)
        if start >= 0:
            start = page.rfind("<", 0, start + 1)
            break
    body = page[start:] if start >= 0 else page
    for end in ("<devsite-content-footer", "</article>", 'class="article-survey', "</main>"):
        e = body.find(end)
        if e > 0:
            body = body[:e]
            break
    p = _MD()
    p.feed(body)
    md = re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", "".join(p.o))).strip()
    if title and not md.startswith("# "):
        md = f"# {title}\n\n{md}"
    return md


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, r.read().decode("utf-8", "replace"), r.geturl()
        except urllib.error.HTTPError as e:
            if e.code in (404, 410, 403):
                return e.code, "", url
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    return 0, "", url


def fetch(path):
    """Return (path, md_status, md_text, html_status, links, final_path)."""
    if "--slow" in sys.argv:
        time.sleep(6)
    hs, page, final = get(HOST + path + QUERY)
    final_path = norm(final, path) or path
    links = set()
    if hs == 200:
        for h in re.findall(r'href="([^"]+)"', page):
            n = norm(h, final_path)
            if n:
                links.add(n)
    ms, md = hs, ""
    if hs == 200 and MD_SUFFIX:
        ms, md, _ = get(HOST + final_path + MD_SUFFIX)
    if hs == 200 and (ms != 200 or not md.strip()) and final.startswith(HOST):
        md = html_to_md(page)
        ms = 200 if len(md) > 200 else 404
        if ms == 200:
            md = "<!-- converted from HTML: this page has no markdown version -->\n" + md
    if ms == 200:
        for h in re.findall(r"\]\(([^)\s]+)", md):
            n = norm(h, final_path)
            if n:
                links.add(n)
    return path, ms, md, hs, links, final_path


def main():
    global HOST, SCOPES, SEEDS, MD_SUFFIX, QUERY
    out = sys.argv[1]
    arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    HOST = arg("--host", HOST)
    if arg("--scopes"):
        SCOPES = tuple(arg("--scopes").split(","))
        SEEDS = list(SCOPES)
    if arg("--seeds"):
        SEEDS = [l.strip() for l in open(arg("--seeds")) if l.strip()]
    if "--no-md" in sys.argv:
        MD_SUFFIX = ""
    QUERY = arg("--query", "")
    follow = "--no-follow" not in sys.argv
    discover_only = "--discover-only" in sys.argv
    cap = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 9
    os.makedirs(os.path.join(out, "pages"), exist_ok=True)
    seen, queue, manifest, missing, dead = set(SEEDS), list(SEEDS), {}, [], []
    done = 0
    slow = "--slow" in sys.argv  # one request every 6 seconds, for hosts that rate-limit
    with cf.ThreadPoolExecutor(1 if slow else 6) as pool:
        while queue and done < cap:
            batch, queue = queue[:60], queue[60:]
            for path, ms, md, hs, links, final in pool.map(fetch, batch):
                done += 1
                for l in links if follow else ():
                    if l not in seen:
                        seen.add(l)
                        queue.append(l)
                if hs != 200:
                    dead.append(f"{hs} {path}")
                    continue
                if final != path:
                    seen.add(final)
                    if final in manifest:
                        continue
                if ms != 200 or not md.strip():
                    missing.append(final)
                    continue
                title = (re.search(r"^# (.+)$", md, re.M) or [None, final])[1].strip()
                manifest[final] = {
                    "url": HOST + final, "title": title, "bytes": len(md.encode()),
                    "tokens": len(md) // 4, "sha": hashlib.sha1(md.encode()).hexdigest()[:12],
                }
                if not discover_only:
                    fp = os.path.join(out, "pages", final.lstrip("/") + ".md")
                    os.makedirs(os.path.dirname(fp), exist_ok=True)
                    with open(fp, "w") as f:
                        f.write(f"<!-- source: {HOST}{final} -->\n{md}")
            print(f"done {done}  queued {len(queue)}  pages {len(manifest)}", flush=True)
    with open(os.path.join(out, "manifest.json"), "w") as f:
        json.dump({"fetched": time.strftime("%Y-%m-%d"), "pages": dict(sorted(manifest.items()))}, f, indent=1)
    with open(os.path.join(out, "missing.txt"), "w") as f:
        f.write("\n".join(sorted(set(missing))) + "\n")
    with open(os.path.join(out, "dead.txt"), "w") as f:
        f.write("\n".join(sorted(dead)) + "\n")
    print(f"pages {len(manifest)}  no-markdown {len(set(missing))}  dead {len(dead)}  left-in-queue {len(queue)}")


if __name__ == "__main__":
    main()
