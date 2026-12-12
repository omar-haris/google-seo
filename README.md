<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7C83FF" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/Claude%20Code-skill-7C83FF" alt="Claude Code skill">
  <img src="https://img.shields.io/badge/Google%20pages-2%2C380-4ADE80" alt="2,380 Google pages">
  <a href="https://github.com/omar-haris/google-seo/stargazers"><img src="https://img.shields.io/github/stars/omar-haris/google-seo?style=flat&color=F5B841" alt="GitHub stars"></a>
</p>

# google-seo

> A Claude Code skill that does SEO by Google's own documentation, not by guesswork.

Ask an AI agent about SEO and you get blog folklore: keyword density, llms.txt, "write 2,000 words". Some of it
is outdated and some of it was never true.

This skill gives the agent a local copy of what Google itself published, and tells it to answer from that and
name the page.

## Install

```sh
git clone https://github.com/omar-haris/google-seo ~/.claude/skills/google-seo
```

Start a new Claude Code session. That's all.

## How to use

Just ask. The skill loads when the task is about search.

| When | Say something like |
|---|---|
| Building, from day zero | "We are starting a new store. Plan the URLs, sitemap, structured data and titles with google-seo." |
| Auditing a finished site | "Audit this project with google-seo and give me the score and the fixes." |
| Fixing | "Fix every Critical and High finding, then check again." |
| A traffic drop or penalty | "Our traffic fell after the last core update. What does Google say to do?" |
| AI content and AI search | "Can we publish AI-written pages? How do we appear in AI Overviews and AI Mode?" |
| One exact question | "What does Google require for Product structured data?" |

Each finding comes as: issue → evidence → Google's rule, with the source page → fix → priority.

## How it works

Three layers. The agent reads only what the task needs.

| Layer | What | Size |
|---|---|---|
| `SKILL.md` | The two modes (build, audit and fix), a routing table, the rules for answering | about 100 lines |
| `references/guide/` | The rules in short form, 20 topics | 20 files |
| `references/sources/` | Google's own pages, word for word, with an index that gives each page's size | 2,380 pages |

When a short rule and a Google page disagree, the Google page wins.

## What it covers

- **Google Search Central and Crawling docs:** every page, plus the Search APIs and the updates changelog.
- **Every Search Central blog post,** 2005 to 2026.
- **Chrome and web.dev:** Lighthouse audits (SEO, performance, accessibility, agentic browsing), CrUX, Core Web
  Vitals, and all Modern Web Guidance guides.
- **AI:** AI-generated content, AI Overviews, AI Mode, Google-Extended and the other AI controls, GEO/AEO, and
  the myths around them.
- **A scored audit checklist** of 111 checks, also as a spreadsheet in `assets/`.

Topics: crawling, robots.txt, sitemaps, canonicals, redirects, JavaScript SEO, structured data, titles and
snippets, images and video, international and ecommerce SEO, site moves, spam policies, manual actions, Search
Console.

The copy was taken on 2026-12-01; the pages Google changed up to 2026-12-12 were refreshed. To refresh it
(Python 3, nothing to install):

```sh
python3 scripts/sync.py out && cp -R out/pages/. references/sources/google-search/
python3 scripts/build_index.py .
```

Google's help-centre pages (Search Console Help) are not openly licensed, so they are not in this repository.
[references/sources/README.md](references/sources/README.md) has the command to fetch your own copy, and lists
what else is not covered.

## Not from Google

This is an unofficial project. It is not made, endorsed or reviewed by Google. Google guarantees no crawling,
indexing or ranking, and neither does this skill.

## License

The skill, guide files and scripts: [MIT](LICENSE). The pages under `references/sources/` are © Google and
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (code samples
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)), copied unchanged from developers.google.com,
developer.chrome.com and web.dev; each file names its source page on the first line.
