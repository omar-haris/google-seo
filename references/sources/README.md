# Sources

Copies of the publishers' own pages, taken on **2026-12-01**. These are the truth for this skill.
**2026-12-12:** the pages in the documentation changelog from 1 to 11 December were downloaded again (20 pages,
including two new blog posts). Google moved its ranking pages to `/search/docs/ranking/` and renamed four pages; the
old copies were removed. Pages Google downloads now carry a title line, `.md.txt` links and a feedback footer.
Later the same day: the Search Console API reference (developers.google.com/webmaster-tools, 30 pages) was added, and
two more moved pages were fixed (reviews system → `/search/docs/ranking/`, aggregator features → regional differences).
Each file starts with `<!-- source: URL -->`. Find pages through `INDEX.md` and the files in `index/`.

| Folder | What | Pages | How it was copied |
|---|---|---|---|
| `google-search/` | developers.google.com/search, /crawling and /webmaster-tools: all docs, Search APIs (Indexing API, Search Console API), help, case studies, the updates changelog, and every Search Central blog post 2005–2026 | 2,032 | Google's own markdown (`<page>.md.txt`). 7 pages have no markdown and were converted from HTML (marked on line 2). |
| `search-console-help/` | support.google.com/webmasters answers and topics | 168 | Converted from HTML. Incomplete: see `PENDING.md`. |
| `chrome/` | developer.chrome.com: Lighthouse (SEO, performance, accessibility, best practices, agentic browsing), CrUX, Modern Web Guidance (all guides), and pages the Search docs link to | 339 | Chrome's own markdown. |
| `web-dev/` | web.dev: Core Web Vitals articles and pages the Search docs link to | 40 | web.dev's markdown or converted HTML. |

## How pages were found
`scripts/sync.py` starts at each section's home page and follows every link and navigation entry inside the
section until no new page is left. Google's sitemap files timed out, so the page count could not be checked a
second way: a page that nothing links to would be missed.

## Help-centre pages (not in the public copy)
Pages on support.google.com are not openly licensed, so `search-console-help/` is left out of the public
repository. `scripts/help-pages.txt` lists the 370 help pages the Search docs link to. To fetch your own copy
(slow on purpose, the help centre rate-limits; about 40 minutes):

    python3 scripts/sync.py out --host https://support.google.com --scopes /none \
      --seeds scripts/help-pages.txt --no-follow --no-md --query "?hl=en" --slow
    mkdir -p references/sources/search-console-help references/sources/google-help-other
    cp -R out/pages/webmasters/. references/sources/search-console-help/
    rm -rf out/pages/webmasters && cp -R out/pages/. references/sources/google-help-other/
    python3 scripts/build_index.py .

## Not copied
- **202 of those help pages** (Merchant Center, Web Search help, Analytics, Business Profile, and 49 Search Console
  Help answers) were never read when this copy was made: Google rate-limited the help centre.
- **Search Status Dashboard** (live data): `scripts/ranking_updates.py` reads its feed; `../06-ranking/` has the history
  and what each announcement said.
- Help-centre community threads (owners' reports, not Google docs): seven drop cases are summarised in guide 20,
  section 20.4b. Translated versions of pages (English only).

## Local only (kept on the maintainer's machine, not in the public repository)
Not openly licensed, so `google-help-other/` stays out of git (`.gitignore`). On 12 Dec 2026 it got, for the spam and
traffic-drop work: Web Search help answers the spam pages link to (`websearch/`), the How Search Works pages
(`howsearchworks/`), 13 blog.google posts about spam, scams, raters and testing (`blog-google/`), and the text of the
Search Quality Rater Guidelines of 10 Dec 2026 (`raterhub/`, extracted from the PDF). The notes in
`../03-spam-policies-penalties/` quote what the skill uses from them.

## Notes
- Blog posts are history. An old post can describe a feature that no longer exists; the docs pages win.
- Licence: the pages in `google-search/`, `chrome/` and `web-dev/` are © Google, published under
  CC BY 4.0 (code samples Apache 2.0). They are copied unchanged apart from the `source:` line, and the 7 pages
  marked "converted from HTML". Help-centre pages are not openly licensed (see above).
- Refresh: run `scripts/sync.py` then `scripts/build_index.py` (Python 3 only).
