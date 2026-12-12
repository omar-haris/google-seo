# Spam detection, spam updates and sudden drops (AI-built sites included)
Use this file when a site got impressions and clicks after launch and then lost most or all of them while the site
still "works fine", when someone asks how Google finds spam, or "is this a penalty?". Read `16-risk-register-remove-demote-restrict.md`
for the fixes per manual action and `02-essentials-and-spam-policies.md` for the policies themselves.

Sources (under `references/sources/google-search/search/` unless marked): `docs/ranking/spam-updates.md`,
`docs/essentials/spam-policies.md`, `docs/ranking/core-updates.md`, `docs/fundamentals/using-gen-ai-content.md`,
the webspam reports in `blog/2016/05`, `2017/04`, `2018/06`, `2019/03`, `2020/06`, `2021/04`, `2022/04`, `2023/04`,
`blog/2024/03/core-update-spam-policies.md`, the How Search Works page
https://www.google.com/search/howsearchworks/how-search-works/detecting-spam/ (notes in
`../03-spam-policies-penalties/how-google-detects-spam.md`) and the Search Status Dashboard
(`../06-ranking/search-status-dashboard-ranking-update-history.md`).

### 20.1 How Google finds spam (Google's own words)
- **Scale.** "Our systems find 40 billion spammy pages every day" (How Search Works; the same number is in the 2020
  report, and 2019 said 25 billion). More than 99% of visits from Search are spam-free (2019–2022 reports).
- **Automated first, people second.** Automated systems "detect the vast majority of spam"; the rest is handled by a
  spam team that reviews pages and takes **manual actions**, with a notice in Search Console.
- **Three checkpoints** (2020 and 2022 webspam reports):
  1. **At crawl time.** Content detected as spam may never be indexed. Since 2022, SpamBrain catches more spam "when we
     first visit a page and not index it at all".
  2. **After indexing, at serving time.** "Systems that analyze the content that is included in our index. When you
     issue a search, they work to double-check if the content that matches might be spam. If so, that content won't
     appear in the top search results."
  3. **Manual review** of what is left. What reviewers learn goes back into the automated systems.
  So a page can be indexed, rank, get clicks, and **later** be judged spam and fall out of the top results, with no
  change on the site and no message.
- **SpamBrain** is the AI-based spam system, launched in 2018. It found nearly 6× more spam sites in 2021 than in 2020,
  and 5× more in 2022 than in 2021 (200× its launch level). In 2022 it was trained to find **sites that build spammy
  links and sites made to pass links** (50× more link-spam sites than the previous link spam update), and hacked spam
  detection improved 10×.
- **It looks at patterns across sites, not only single pages.** "Utilizing machine learning and large language
  models, our spam-fighting systems are able to … [identify] subtle patterns and connections that might indicate
  spammy sites **even when the sites might appear legitimate at first glance**" (How Search Works). A site that looks
  normal to its owner is no proof that the systems see it as normal.
- **Google's own tools are watched too.** Spammers who verified hacked sites in Search Console and used Request
  Indexing to push spam were caught by AI that flags suspicious verifications (2020). Indexing API submissions go
  through spam detection, and quota abuse can get access revoked.
- **Spam reports** from users train the systems and can lead to manual actions (spam policies page).
- Google keeps the details secret on purpose: after the 1999 PageRank paper, spammers started paying each other for
  links (How Search Works).

### 20.2 What Google has gone after, year by year
| Year | Main targets (webspam reports, then dashboard and blog) |
|---|---|
| 2015 | Hacked sites (+180%), thin and scraped content. 4.3 million manual-action messages, 400,000 spam reports |
| 2016 | Hacked sites (+32%), sneaky mobile redirects from widgets and ad networks, Penguin made real-time, 10,000+ structured-data manual actions |
| 2017 | Hacking, comment and forum spam on popular CMSs, unnatural links (cut by almost half) |
| 2018 | Hacked spam, user-generated spam (−80%), link spam. SpamBrain launched |
| 2019 | **Auto-generated and scraped sites** with fake buttons, heavy ads and redirects (−60%), 90% of link spam caught, `sponsored`/`ugc` link attributes |
| 2020 | **Auto-generated and scraped content −80%** "compared to a couple of years ago", Request Indexing abuse, tech-support scams |
| 2021 | SpamBrain 6×, link spam update, scams −40%, harassment and exploitative removal sites, product reviews |
| 2022 | SpamBrain 5×, crawl-time detection, link spam 50×, hacked 10×, scams −50% in all languages, spam policies rewritten (Search Essentials). Feb 2023: AI-generated content guidance |
| 2023 | October spam update, helpful content update (September), reviews updates |
| 2024 | March: **three new policies** (expired domain abuse, scaled content abuse, site reputation abuse) with a spam update and a 45-day core update. Spam updates in June and December |
| 2025 | August spam update (27 days) |
| 2026 | **Five spam updates** (24 Mar, 24 Jun, 18 Aug, 24 Sep, 8 Dec), back button hijacking enforced from 15 June, spam policies cover generative AI responses, site reputation change for the EEA (30 Aug) |
The line runs straight from "thin, scraped content" (2015) to "auto-generated content" (2019–2020) to **scaled content
abuse "no matter how it's created"** (2024). Mass-produced pages have been a named target for ten years. AI only made
them cheaper to produce.

### 20.3 Spam updates
- Detection runs all the time. A **spam update** is a notable improvement to it, posted on the Search Status
  Dashboard (`docs/ranking/spam-updates.md`; the page moved from `docs/appearance/` in December 2026).
- After a drop in a spam update: review the spam policies. "Making changes may help a site improve if our automated
  systems learn **over a period of months** that the site complies." After a **link** spam update, the benefit
  the links gave is lost and **cannot be regained**: there is nothing to fix back.
- **Cadence.** In 2026 each spam update "applies globally and to all languages" and rolled out in 1 to 15 days. With
  five spam updates and four core updates in one year, a new site almost always meets one in its first one to three months.
- Line up the drop date with the updates: `python3 scripts/ranking_updates.py --near <YYYY-MM-DD>` (live dashboard
  feed, about the last 12 months). For older dates, see the history note.
- A **core** update is not a spam finding. A drop there means other pages were judged more helpful; improve the whole
  site (`13-monitoring-and-debugging.md` §13.3).

### 20.4 "Launched, got traffic, lost everything a month later"
Find which of these it is before changing anything.

| Cause | Typical signs | Where to look |
|---|---|---|
| **Spam classification after indexing** (SpamBrain, all the time or in a spam update) | Sharp, site-wide drop in impressions on most queries, often close to a spam update date. Pages still show as indexed. No message | Dashboard dates, URL Inspection ("URL is on Google"), Performance report |
| **Manual action** (pure spam, thin content, scaled content, unnatural links, structured data) | Message and email. Whole site or sections gone | Manual Actions report |
| **Core ranking re-evaluation** (site-wide signals and classifiers, `core-updates.md`) | Positions slide, mostly at a core update. Some impressions remain | Dashboard dates, positions by query |
| **Index shrinking** | The number of indexed pages falls. "Crawled – currently not indexed", "Duplicate, Google chose different canonical", soft 404 | Page Indexing report, trend over time |
| **Googlebot blocked while people are not** (WAF, bot protection, "block AI bots" switches, rate limits, free-tier caps) | 403/429/5xx or challenge pages for Googlebot only. Pages drop out over days to weeks | Crawl Stats > Host status and responses, CDN/WAF logs, URL Inspection live test |
| **Hacked or injected spam** shown only to Google (cloaking) | Strange titles or languages in results, unknown URLs | `site:` with spam words, Security Issues, URL Inspection rendered HTML |
| **Discover traffic ended** | The "traffic" was Discover, which is volatile and has its own core updates | Performance report > Discover |
| **Demand or results page changed** | Impressions fell for the whole topic, or the SERP added features | Google Trends, the queries themselves |
| **Early rankings settling** | Google's documents do not describe a "honeymoon". SEO practitioners often see new pages rank for a short time and then settle. Treat this as **industry observation**, and rule out every cause above first | |

Google's own list for "a dramatic, persistent drop in position" (Search Console Help, "Why did my site traffic drop?",
https://support.google.com/webmasters/answer/9079473): another
site improved; your content went stale; Google has problems finding or reading the site (Page Indexing errors); you
lost a search feature; fewer or worse sites link to you; a ranking or reporting change (blog, Data Anomalies page).

**Triage, in this order. Write down the evidence for each step.**
1. **Dates and shape.** Performance report, 16 months, by day: the first day of the drop; impressions and clicks;
   whole site or some sections; countries; search type (Web, Image, Discover, News).
2. **Updates.** `scripts/ranking_updates.py --near <first day>`.
3. **Manual Actions and Security Issues reports.** If either has an entry, follow `16-risk-register-…`.
4. **Indexing.** URL Inspection on 5–10 key URLs: indexed or not, Google-selected canonical equal to yours, live test
   returns 200 with the full content in the rendered HTML. Page Indexing report: indexed count over time and the reasons.
5. **Crawling.** Crawl Stats: host status, responses by day (403, 429, 5xx), response time. Check CDN/WAF logs for
   verified Googlebot requests that were challenged or refused.
6. **Brand test** (an industry heuristic, not in Google's documents): search the exact site name and domain. If the
   site is indexed but missing even for its own name, suspect a site-level spam or quality judgement. If it ranks for
   its name but for nothing else, suspect page-level quality or relevance.
7. **Content audit** against the spam policies and the patterns in 20.5, page type by page type.
8. **Decide.** Technical → fix and ask for a recrawl. Manual action → fix every page, then a reconsideration request.
   Algorithmic spam → remove or rework the violating content, then wait months. Core → improve the whole site.
   There is **no reconsideration request for an algorithmic drop**: nothing exists to reconsider.

### 20.5 Patterns in AI-built sites that match the spam policies
These are the shapes the policies and rater guidelines name. They are easy to produce by accident when an AI agent
builds a whole site at once.

| Pattern | Policy or system | Fix |
|---|---|---|
| Hundreds of pages at launch from one template with one word changed (cities, "best X for Y", glossaries, comparisons, tool pages) | Scaled content abuse, doorway abuse | Keep only pages that give something unique. Merge, noindex or remove the rest |
| Rewrites or summaries of top-ranking pages with nothing new | Scaled content abuse, scraping. Raters: Lowest when "all or almost all" main content is AI-generated with little effort | Add first-hand data, tests, original photos, real expertise |
| Several of your own sites built from the same template and text, linking to each other | "Creating multiple sites with the intent of hiding the scaled nature of the content", link schemes (excessive cross-linking) | One strong site per subject. No network of linked sites |
| Invented authors, AI headshots, fake credentials, testimonials or reviews; `AggregateRating` with no real reviews | Deception, review snippet guidelines (no fake reviews), structured data manual action | Real people and real reviews only. Remove the markup otherwise |
| "Tools" (calculators, generators) that do not work or only lead to ads | Misleading functionality | Make them work or remove them |
| The whole site auto-translated into many languages with no review | Scaled content abuse | Translate only what people review and need |
| A page for every keyword or fan-out variant | AI optimization guide ("avoid overdoing it"), doorway abuse | One strong page per need |
| A bought expired domain with another history | Expired domain abuse | A new, original site for people is fine. Repurposing the old reputation is not |
| Mass Request Indexing, or the Indexing API for normal pages | Indexing API is only for JobPosting and BroadcastEvent. Submissions are spam-checked and access can be revoked | Sitemaps and links. Patience |
| Bought links, link packages, guest-post networks | Link spam (SpamBrain finds both buyers and sellers) | Stop. After a link spam update the gain is gone anyway |
| Unreviewed facts, invented statistics, health or money advice | Reliability, YMYL, `using-gen-ai-content.md`: "generative AI outputs may contain inaccuracies"; fact-check everything, metadata included | Human fact-check and sources |

**Technical traps that generated code often has** (not spam, but they look exactly like a sudden drop):
- Client-side rendering only, so Google gets an empty shell, and every unknown route returns 200 ("avoid soft 404
  errors in single-page apps", JS SEO basics).
- Every page has a canonical pointing to the home page or to one fixed URL, so Google folds all pages into one.
- One title and description on every page.
- `noindex` or `Disallow: /` left from staging, or switched on by an environment variable in production.
- A sitemap that lists `localhost`, preview or wrong-host URLs. The platform subdomain (`*.vercel.app`,
  `*.netlify.app`, `*.pages.dev` and the like) left indexable next to the real domain.
- Bot protection, "block AI crawlers" switches or rate limits that also hit Googlebot (checklist A5).
- An invalid `<head>`: an `img` or `iframe` before the meta tags ends the head early (checklist B2).

### 20.6 Launch gate for AI-built sites
Before launch, pass these checks in `../13-audit/scored-audit-checklist.md`: A4, A5, A6, A10, B1, B2, B3, B5, B7, B10,
C5, C6, C7, C9, C12, E3. Also:
- Launch with fewer, better pages. Grow at a human pace with editorial review. Scale without value is what the
  systems look for.
- Every page needs a reason to exist for a person: answer Who, How and Why (`03-content-quality.md`).
- A person fact-checks every claim and the metadata (title, description, alt text, structured data).
- One site per subject or brand. No cross-linked network of sister sites with the same template.
- Verify Search Console on launch day, submit the sitemap, and note the baseline (indexed pages, impressions).
  Look again after each update on the dashboard.

### 20.7 Recovery, and what not to do
**Do**
- Fix the cause across the whole site, not only on the top pages. For scaled content, remove or noindex the
  low-value pages, merge what overlaps, and rewrite what stays with real value.
- Expect months. Spam: "over a period of months". Core: "it could take several months … that could mean waiting until
  the next core update" (`core-updates.md`).
- Manual action: fix every affected page, then a reconsideration request that explains the problem, the steps and
  the results. Say so if you bought the domain with its history.
- Add a custom annotation in the Performance report for each fix, to see later what changed.

**Don't**
- Move the content to a new domain, subdomain or folder to escape. That is **policy circumvention** and leads to
  broader action.
- Push URLs through Request Indexing or the Indexing API again and again.
- Buy links or "authority" to make up for the loss, or disavow everything without looking.
- Change dates or run AI paraphrases over pages and call it an update.
- Delete everything and relaunch the same content on a fresh domain.
- File a reconsideration request without a manual action. There is nothing to reconsider.
