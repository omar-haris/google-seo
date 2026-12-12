#!/usr/bin/env python3
"""Count what a site's sitemaps ask Google to index: URLs by page type and language, hreflang alternates,
lastmod freshness, and (optional) whether a random sample of the listed URLs is really indexable.

Use it to measure a site's footprint before the content audit (guide/20 §20.4, checklist B7 and C6): how many
pages it puts up, multiplied by every hreflang alternate, against how many have something of their own.

Usage:  sitemap_inventory.py https://www.example.com/              sitemaps from robots.txt (else /sitemap.xml)
        sitemap_inventory.py https://www.example.com/sitemap.xml   start from this sitemap or sitemap index
        sitemap_inventory.py https://www.example.com/ --max-files 4
                read only 4 sitemap files, spread over the file-name groups, and estimate the rest
        sitemap_inventory.py https://www.example.com/ --check 20
                also fetch 20 random listed URLs: status code, noindex, canonical
Options: --max-files N (default all), --check N (default 0), --seed S (random sample), --timeout SECONDS (30)

Reads sitemap indexes, gzip files and plain-text sitemaps; at most 4 requests at a time. Page type = the first path
segment after an optional locale prefix (/en/, /pt-br/), plus one "/*" for each deeper segment. The estimate for
unread files assumes they look like the read files of the same name group (digits ignored). Needs Python 3 only.
Sources: docs/crawling-indexing/sitemaps/build-sitemap.md (50,000 URLs / 50 MB, lastmod, canonical URLs only),
docs/specialty/international/localized-versions.md (hreflang in sitemaps).
"""
import collections
import concurrent.futures as cf
import datetime as dt
import html.parser
import io
import random
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib

UA = "google-seo-skill sitemap_inventory"
WORKERS = 4
MAX_SITEMAP = 50 * 1024 * 1024
LOCALE = re.compile(r"^(?:[a-z]{2}|[a-z]{2,3}[-_](?:[a-z]{2}|\d{3}|[a-z]{4}))$", re.I)
DIRECTIVES = ("max-snippet", "max-image-preview", "max-video-preview", "unavailable_after")
W3C = re.compile(r"^\d{4}(-\d{2}(-\d{2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})?)?)?)?$")


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


TIMEOUT = float(arg("--timeout", "30"))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def get(url, follow=True, limit=None):
    """Return (status, headers, body bytes). gzip bodies are unpacked."""
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = opener.open(req, timeout=TIMEOUT)
    except urllib.error.HTTPError as e:
        return e.code, e.headers, b""
    with r:
        raw = r.read(limit) if limit else r.read()
        status, headers = r.status, r.headers
    if raw[:2] == b"\x1f\x8b":  # .gz file or gzip transfer: unpack, tolerating a truncated read
        raw = zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(raw, MAX_SITEMAP + 1)
    return status, headers, raw


def local(tag):
    return tag.rsplit("}", 1)[-1]


def name_group(url):
    return re.sub(r"\d+", "#", urllib.parse.urlsplit(url).path.rsplit("/", 1)[-1]) or "/"


def page_type(path):
    segs = [s for s in path.split("/") if s]
    locale = None
    if segs and LOCALE.match(segs[0]):
        locale = segs.pop(0).lower()
    if not segs:
        return "/", locale
    deeper = len(segs) - 1
    return segs[0] + "/*" * min(deeper, 3) + ("/..." if deeper > 3 else ""), locale


class Stats:
    def __init__(self, check, seed):
        self.urls = 0
        self.types = collections.Counter()
        self.locales = collections.Counter()
        self.hosts = collections.Counter()
        self.alt_entries = 0
        self.alt_links = 0
        self.hreflangs = collections.Counter()
        self.clusters = set()
        self.implied = 0
        self.lastmod_missing = self.lastmod_bad = self.lastmod_future = 0
        self.lastmod_days = collections.Counter()
        self.sample, self.k, self.rng = [], check, random.Random(seed)

    def add(self, loc, lastmod, alts, today):
        self.urls += 1
        u = urllib.parse.urlsplit(loc)
        self.hosts[u.netloc.lower()] += 1
        t, locale = page_type(u.path)
        self.types[t] += 1
        self.locales[locale or "(none)"] += 1
        if alts:
            self.alt_entries += 1
            self.alt_links += len(alts)
            for lang, _ in alts:
                self.hreflangs[lang.lower()] += 1
        cluster = {loc} | {h for _, h in alts}
        key = hash(min(cluster))
        if key not in self.clusters:
            self.clusters.add(key)
            self.implied += len(cluster)
        if not lastmod:
            self.lastmod_missing += 1
        elif not W3C.match(lastmod) or ("T" in lastmod and not re.search(r"(Z|[+-]\d{2}:\d{2})$", lastmod)):
            self.lastmod_bad += 1
        elif len(lastmod) >= 10:
            d = dt.date.fromisoformat(lastmod[:10])
            self.lastmod_days[d] += 1
            if d > today + dt.timedelta(days=1):
                self.lastmod_future += 1
        if self.k:  # reservoir sample for --check
            if len(self.sample) < self.k:
                self.sample.append(loc)
            elif (j := self.rng.randrange(self.urls)) < self.k:
                self.sample[j] = loc


def parse(body):
    """Yield ('sitemap', loc) or ('url', loc, lastmod, [(hreflang, href)])."""
    if not body.lstrip()[:1] == b"<":  # plain-text sitemap: one URL per line
        for line in body.decode("utf-8", "replace").splitlines():
            if line.strip().startswith("http"):
                yield ("url", line.strip(), None, [])
        return
    loc = lastmod = None
    alts, depth = [], 0
    for event, el in ET.iterparse(io.BytesIO(body), events=("start", "end")):
        tag = local(el.tag)
        if event == "start":
            depth += 1
            if tag in ("url", "sitemap"):
                loc, lastmod, alts = None, None, []
            continue
        depth -= 1
        if tag == "loc" and depth == 2:  # <urlset><url><loc>, not <image:loc> deeper down
            loc = (el.text or "").strip()
        elif tag == "lastmod" and depth == 2:
            lastmod = (el.text or "").strip()
        elif tag == "link" and el.get("rel") == "alternate" and el.get("hreflang"):
            alts.append((el.get("hreflang"), el.get("href", "")))
        elif tag == "sitemap" and loc:
            yield ("sitemap", loc)
        elif tag == "url":
            if loc:
                yield ("url", loc, lastmod, alts)
            el.clear()


def find_roots(start):
    u = urllib.parse.urlsplit(start)
    if u.path not in ("", "/"):
        return [start]
    base = f"{u.scheme}://{u.netloc}"
    status, _, body = get(base + "/robots.txt")
    roots = []
    if status == 200:
        for line in body.decode("utf-8", "replace").splitlines():
            if line.split(":", 1)[0].strip().lower() == "sitemap" and ":" in line:
                roots.append(line.split(":", 1)[1].strip())
    print(f"robots.txt: HTTP {status}, {len(roots)} Sitemap line(s)")
    return list(dict.fromkeys(roots)) or [base + "/sitemap.xml"]


def fetch_sitemap(url):
    try:
        status, _, body = get(url)
    except Exception as e:  # network error: report and go on
        return url, f"error {type(e).__name__}", []
    if status != 200:
        return url, f"HTTP {status}", []
    note = "over 50 MB uncompressed" if len(body) > MAX_SITEMAP else ""
    try:
        return url, note, list(parse(body[:MAX_SITEMAP]))
    except ET.ParseError as e:
        return url, f"XML error {e}", []


def pick(files, n):
    """Round-robin over file-name groups so a sample sees every kind of sitemap."""
    groups = collections.OrderedDict()
    for f in files:
        groups.setdefault(name_group(f), []).append(f)
    queues = [list(v) for v in groups.values()]
    out = []
    while len(out) < n and any(queues):
        for q in queues:
            if q and len(out) < n:
                out.append(q.pop(0))
    return out


class Head(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.robots, self.canonical = [], None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta" and a.get("name", "").lower() in ("robots", "googlebot"):
            self.robots.append(a.get("content", "").lower())
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split() and self.canonical is None:
            self.canonical = a.get("href", "")


def check_url(url):
    try:
        status, headers, body = get(url, follow=False, limit=2 * 1024 * 1024)
    except Exception as e:
        return url, f"err {type(e).__name__}", "", ""
    if 300 <= status < 400:
        return url, str(status), "", "-> " + (headers.get("Location") or "?")
    rules = []
    for v in headers.get_all("X-Robots-Tag") or []:
        scoped = re.match(r"\s*([\w-]+)\s*:", v)  # "otherbot: noindex" is not for Google
        if scoped and scoped.group(1).lower() not in ("googlebot",) + DIRECTIVES:
            continue
        rules.append(v.lower())
    h = Head()
    if status == 200:
        h.feed(body.decode(headers.get_content_charset() or "utf-8", "replace"))
        rules += h.robots
    noindex = "noindex" if any(re.search(r"\b(noindex|none)\b", r) for r in rules) else "-"
    link = re.search(r'<([^>]+)>\s*;\s*rel="?canonical"?', headers.get("Link") or "")
    canon = h.canonical or (link.group(1) if link else None)
    if canon is None:
        cstate = "no canonical"
    else:
        canon = urllib.parse.urljoin(url, canon.strip())
        cstate = "self" if canon == url else "-> " + canon
    return url, str(status), noindex, cstate


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def main():
    args = sys.argv[1:]
    valued = {"--max-files", "--check", "--seed", "--timeout"}
    plain = [a for i, a in enumerate(args) if not a.startswith("-") and (i == 0 or args[i - 1] not in valued)]
    if not plain or {"-h", "--help", "help"} & set(args):
        print(__doc__.strip())
        return
    start = plain[0]
    if "://" not in start:
        start = "https://" + start
    max_files = int(arg("--max-files", "0")) or None
    check = int(arg("--check", "0"))
    stats = Stats(check, arg("--seed"))
    today = dt.datetime.now(dt.timezone.utc).date()

    files, results, notes = [], {}, []
    with cf.ThreadPoolExecutor(WORKERS) as pool:
        # 1. Read the root sitemaps. An index lists sitemap files; those are read in step 2.
        for url, note, items in pool.map(fetch_sitemap, find_roots(start)):
            kids = [i[1] for i in items if i[0] == "sitemap"]
            if kids:
                print(f"sitemap index: {url} ({len(kids):,} sitemaps)")
                files += kids
            else:
                files.append(url)
                results[url] = (note, items)
        all_files = list(dict.fromkeys(files))
        chosen = pick(all_files, max_files) if max_files else all_files
        # 2. Read the chosen sitemap files (at most 4 at a time).
        for url, note, items in pool.map(fetch_sitemap, [f for f in chosen if f not in results]):
            if any(i[0] == "sitemap" for i in items):
                note = "a sitemap index inside an index; nested indexes are not allowed (large-sitemaps.md)"
            results[url] = (note, items)

    read_per_group = collections.defaultdict(list)
    for f in chosen:
        note, items = results[f]
        n = 0
        for i in items:
            if i[0] == "url":
                stats.add(i[1], i[2], i[3], today)
                n += 1
        if note:
            notes.append(f"{f}: {note}")
        if n > 50000:
            notes.append(f"{f}: {n:,} URLs (limit 50,000)")
        read_per_group[name_group(f)].append(n)

    total_groups = collections.Counter(name_group(f) for f in all_files)
    est = sum(sum(v) / len(v) * total_groups[g] for g, v in read_per_group.items() if v)
    unread = sum(c for g, c in total_groups.items() if g not in read_per_group)
    u = stats.urls
    print(f"\nsitemap files: read {len(chosen)} of {len(all_files)}")
    print(f"URLs listed in the files read: {u:,}")
    if len(chosen) < len(all_files):
        print(f"estimate for all files: ~{est:,.0f} URLs (by file-name group"
              + (f"; {unread} files in groups not read are not counted)" if unread else ")"))
        for g, c in total_groups.most_common():
            v = read_per_group.get(g)
            line = f"{sum(v) / len(v):,.0f} URLs per file read" if v else "not read"
            print(f"  {g:<40} {c:>5} files, {line}")
    if len(stats.hosts) > 1:
        print("hosts: " + ", ".join(f"{h} {c:,}" for h, c in stats.hosts.most_common(10)))

    print("\nby page type (locale prefix removed):")
    types = stats.types
    singles = [t for t, c in types.items() if c == 1 and "/" not in t and t != "/"]
    if len(singles) > 20:
        for t in singles:
            del types[t]
        types["* (one-segment pages)"] = len(singles)
    for t, c in types.most_common(25):
        print(f"  {c:>10,}  {pct(c, u):>4}  /{t.lstrip('/')}")
    if len(types) > 25:
        rest = sum(c for _, c in types.most_common()[25:])
        print(f"  {rest:>10,}  {pct(rest, u):>4}  ({len(types) - 25} other types)")

    print("\nby locale prefix:")
    for loc, c in stats.locales.most_common(15):
        print(f"  {c:>10,}  {pct(c, u):>4}  {loc}")
    if len(stats.locales) > 15:
        print(f"  ... {len(stats.locales) - 15} more")

    if stats.alt_entries:
        langs = stats.hreflangs
        print(f"\nhreflang: {pct(stats.alt_entries, u)} of URLs have alternates, "
              f"{stats.alt_links / stats.alt_entries:.1f} per URL on average, {len(langs)} hreflang values"
              f" ({', '.join(l for l, _ in langs.most_common(12))}{', ...' if len(langs) > 12 else ''})")
        print(f"implied URLs (listed URLs plus every hreflang alternate, counted once): {stats.implied:,}")
        if len(chosen) < len(all_files) and u:
            print(f"  scaled to the estimate above: ~{stats.implied / u * est:,.0f}")
    else:
        print("\nhreflang: no xhtml:link alternates in the files read")

    days = stats.lastmod_days
    dated = sum(days.values())
    print(f"\nlastmod: missing {stats.lastmod_missing:,} ({pct(stats.lastmod_missing, u)}),"
          f" invalid {stats.lastmod_bad:,} (W3C format; a time needs a time zone),"
          f" in the future {stats.lastmod_future:,}")
    if dated:
        last14 = sum(c for d, c in days.items() if d >= today - dt.timedelta(days=14))
        last30 = sum(c for d, c in days.items() if d >= today - dt.timedelta(days=30))
        top_day, top_c = days.most_common(1)[0]
        print(f"  in the last 14 days {pct(last14, dated)}, last 30 days {pct(last30, dated)}; "
              f"most common day {top_day} ({pct(top_c, dated)})")
        if last14 >= 0.3 * dated:
            print("  If the pages did not really change that much, this is a sync timestamp, not a lastmod:"
                  " Google uses lastmod only if it is consistently and verifiably accurate.")
    for n in notes:
        print("note: " + n)

    if stats.sample:
        print(f"\ncheck of {len(stats.sample)} random listed URLs (sitemaps should list only 200, indexable,"
              " canonical URLs):")
        with cf.ThreadPoolExecutor(WORKERS) as pool:
            rows = list(pool.map(check_url, stats.sample))
        good = 0
        for url, status, noindex, canon in rows:
            good += status == "200" and noindex == "-" and canon == "self"
            print(f"  {status:<5} {noindex:<8} {canon[:60]:<60}  {url}")
        print(f"  {good} of {len(rows)} return 200, are indexable and canonical to themselves")


if __name__ == "__main__":
    main()
