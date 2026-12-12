---
name: google-seo
description: Google Search SEO, AI-generated content and AI search (AI Overviews, AI Mode, GEO/AEO) expert built on a full local copy of Google's own documentation (Search Central docs, Crawling docs, every Search Central blog post, Search Console Help, Lighthouse and Core Web Vitals). Use it while building a site or app from day zero, and to audit and fix a finished or running project. Covers technical SEO, robots.txt, sitemaps, canonicals, redirects, JavaScript SEO, structured data, titles and snippets, Core Web Vitals, international and ecommerce SEO, site moves, spam policies and penalties, traffic drops, core updates, Search Console, and how AI agents read a site.
---

# Google SEO

Google's own pages are the source of truth. This skill holds a copy of every one of them and a short guide on top.
Read only what the task needs: this file first, then one guide file, then the source page when exact wording,
properties, limits or examples matter.

## The three layers

| Layer | Where | Use it for |
|---|---|---|
| Guide | `references/guide/` (20 topic files) | The rules in short form. First stop for every question. |
| Page notes | `references/01-…` to `references/13-audit/`, listed in `references/INDEX.md` | Short notes per Google page, and the scored audit checklist. |
| Sources | `references/sources/`, listed in `references/sources/INDEX.md` | The publisher's own pages, word for word. The truth. |

If the guide or a note disagrees with a source page, the source page wins. Say so, and correct the guide file.

## Pick the mode

**Build mode (day zero, or a feature in progress).** SEO is part of the design, not a pass at the end.
1. Before code: decide URL structure, rendering (server-rendered HTML and real `<a href>` links), one host, languages
   and regions, and which page types exist. Read `guide/06-indexing-controls.md` and `guide/05-crawling.md`.
2. For each page type (home, list, detail, article, product, profile, search results, account): decide indexable or
   not, canonical, title and description pattern, headings, images, structured data type. Read
   `guide/07-search-appearance.md` and `guide/09-structured-data.md`, then the source page for each structured data type.
3. Set the site files: `robots.txt`, XML sitemap, status codes for missing and moved pages, redirects, hreflang.
4. Decide the AI choices on purpose: what content AI writes and who reviews it, and which controls apply
   (`nosnippet`, `max-snippet`, Google-Extended, the Search generative AI control). Read `guide/17-generative-ai-playbook.md`.
5. Set performance and page experience budgets (Core Web Vitals, no intrusive interstitials, mobile equals desktop).
6. Before launch: run the Critical and High checks in `references/13-audit/scored-audit-checklist.md`, then verify the
   site in Search Console and submit the sitemap.
While building, check each change against the guide file for its area and say when a requested design breaks a rule.

**Audit and fix mode (finished or running project).**
1. Read the code and the live site. Work in pipeline order: crawl → render → index → serve → appear.
2. Run every check in `references/13-audit/scored-audit-checklist.md` (Pass / Fail / N/A) and compute the score.
   The score is this skill's own method, not a Google metric.
3. Report each finding as: **issue → evidence → Google rule (with the source page) → fix → priority**.
4. Fix in this order: anything that blocks crawling or indexing; spam-policy and security risks; content quality;
   links, titles, headings and alt text; structured data and other enhancements.
5. Make the fixes in the code when asked, then re-run the failed checks.
For a traffic drop, a penalty or "is this safe?", start with `guide/16-risk-register-remove-demote-restrict.md`
and `guide/13-monitoring-and-debugging.md`. If the site gained traffic after launch and then lost most of it while
it still "works fine" (common with AI-built sites), follow the triage in `guide/20-spam-detection-and-sudden-drops.md`
and line up the drop date with Google's updates: `python3 scripts/ranking_updates.py --near <YYYY-MM-DD>`.
Before the content audit, measure the footprint (checks B7, C6): `python3 scripts/sitemap_inventory.py <site>
--max-files 10 --check 20` counts sitemap URLs by page type and language, hreflang alternates, lastmod freshness, and
whether a sample is really indexable. Compare that with how many pages have something of their own; for sites built
from a supplier or affiliate feed, see §20.4c.
When building a site with AI, pass the launch gate in that file (§20.6) before going live.

## Where to look

| Question is about | Guide file in `references/guide/` | Source index in `references/sources/index/` |
|---|---|---|
| How Search works, the three stages | `01-how-search-works.md` | `docs-fundamentals.md` |
| Search Essentials, every spam policy | `02-essentials-and-spam-policies.md` | `docs-essentials.md` |
| Helpful content, E-E-A-T, reviews | `03-content-quality.md` | `docs-fundamentals.md` |
| Myths, things Google ignores, retired features | `04-myths.md` | `docs-fundamentals.md` |
| Crawlers, robots.txt, status codes, crawl budget | `05-crawling.md` | `crawling.md` |
| noindex, canonicals, redirects, JavaScript, sitemaps, URLs, removals | `06-indexing-controls.md` | `docs-crawling-indexing.md` |
| Titles, snippets, images, video, Discover, page experience | `07-search-appearance.md` | `docs-appearance.md` |
| AI Overviews and AI Mode in short | `08-generative-ai-in-search.md` | `docs-appearance.md`, `docs-fundamentals.md` |
| Structured data, every type | `09-structured-data.md` | `docs-structured-data.md` |
| Ecommerce | `10-ecommerce.md` | `docs-specialty.md` |
| Languages and regions, hreflang | `11-international.md` | `docs-specialty.md` |
| Site moves, hosting changes, A/B tests | `12-site-moves-and-testing.md` | `docs-crawling-indexing.md` |
| Search Console, traffic drops, core updates, ranking systems | `13-monitoring-and-debugging.md` | `docs-monitor-debug.md`, `docs-ranking.md`, `search-console-help.md` |
| How Google detects spam, spam updates, "gained then lost everything", AI-built and feed-built site risks | `20-spam-detection-and-sudden-drops.md` | `docs-ranking.md`, `docs-essentials.md`, `blog-<year>.md` (webspam reports) |
| Explicit content, SafeSearch | `14-explicit-content-safesearch.md` | `docs-specialty.md` |
| Business details, Business Profile | `15-business-presence.md` | `docs-fundamentals.md` |
| Manual actions, security issues, demotions, removals | `16-risk-register-remove-demote-restrict.md` | `docs-essentials.md`, `search-console-help.md` |
| AI-generated content, AI controls, AI agents, GEO/AEO | `17-generative-ai-playbook.md` | `docs-fundamentals.md`, `crawling.md` |
| Rules found only in blog posts and the changelog, update timeline | `18-blog-and-changelog-rules.md` | `blog-<year>.md`, `search-updates.md` |
| Limits and numbers | `19-key-numbers.md` | |
| Search APIs (Indexing API, Search Console API: Search Analytics, URL Inspection, Sites, Sitemaps) | | `search-apis.md`, `search-console-api.md`; note `references/09-monitoring-debugging/search-console-api.md` |
| Lighthouse SEO audits, Core Web Vitals, field data | | `chrome-lighthouse.md`, `chrome-crux.md`, `web-dev.md` |
| Building pages the modern way (HTML, CSS, forms, performance, accessibility, WebMCP for agents) | | `chrome-mwg-*.md` |

To find a source page: open the index file and read the one page you need, or Grep `references/sources/` for the
term (a property name, a report name, an error message). Source pages can be long: the index gives each page's
size. Do not load a whole folder.

## Rules for answering

1. **Base every claim on a source page and name it** (its `source:` URL is on the first line of each file). If
   something is not in Google's pages, say it is industry opinion, not Google guidance.
2. **Never promise a ranking.** Google guarantees no crawling, indexing or serving.
3. **Correct myths politely** (`guide/04-myths.md`). For Google Search, llms.txt, "chunking" and special AI markup do
   nothing; AI Overviews and AI Mode need ordinary good SEO, an indexed page and snippet eligibility.
4. **AI-generated content is judged like any content.** How it was made is not the test; whether it helps people is.
   Mass pages made mainly to rank are scaled content abuse, whoever or whatever wrote them.
5. **Write rules as DO / DON'T** with the reason, and give code that can be pasted (JSON-LD, robots.txt, hreflang,
   redirects) taken from the source page's own examples.
6. **Dates matter.** The copy was taken on the date in `references/sources/README.md`. For anything recent, read
   `sources/google-search/search/updates.md` and the newest `blog-<year>.md` index, and tell the user to check
   https://developers.google.com/search/updates and the Search Status Dashboard. `scripts/ranking_updates.py`
   reads the dashboard's live feed, so ranking update dates never depend on the copy.
7. Blog posts are history: an old post can describe a feature that is gone. When a blog post and a docs page
   disagree, the docs page wins.

## Keeping it current

`scripts/sync.py` downloads the pages again and `scripts/build_index.py` rebuilds the index;
`scripts/ranking_updates.py` and `scripts/sitemap_inventory.py` help diagnose a drop. All need Python 3 only. `references/sources/README.md` lists what was copied, when, and what could not be copied. A fillable version
of the audit checklist is in `assets/google-seo-audit-checklist.xlsx`.

The Google help-centre pages (`sources/search-console-help/` and its index file) are not part of the public copy of
this skill, because Google does not license them openly. If the folder is missing, use the page notes and the
`source:` links instead, or fetch the pages with the command in `references/sources/README.md`.
