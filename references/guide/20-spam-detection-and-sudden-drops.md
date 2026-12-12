# Spam detection, spam updates and sudden drops (AI-built sites included)
Use this file when a site got impressions and clicks after launch and then lost most or all of them while the site
still "works fine", when someone asks how Google finds spam, or "is this a penalty?". Read `16-risk-register-remove-demote-restrict.md`
for the fixes per manual action and `02-essentials-and-spam-policies.md` for the policies themselves.

Sources (under `references/sources/google-search/search/` unless marked): `docs/ranking/spam-updates.md`,
`docs/essentials/spam-policies.md`, `docs/ranking/core-updates.md`, `docs/fundamentals/using-gen-ai-content.md`,
the webspam reports in `blog/2016/05`, `2017/04`, `2018/06`, `2019/03`, `2020/06`, `2021/04`, `2022/04`, `2023/04`,
`blog/2024/03/core-update-spam-policies.md`, the How Search Works page
https://www.google.com/search/howsearchworks/how-search-works/detecting-spam/ (notes in
`../03-spam-policies-penalties/how-google-detects-spam.md`, with the blog.google spam posts), the Search Status
Dashboard and each update's announcement (`../06-ranking/search-status-dashboard-ranking-update-history.md`), the
rater guidelines of 10 Dec 2026 (`../03-spam-policies-penalties/search-quality-rater-guidelines-relevant-to-ai-demotion.md`)
and the Search Console API (`../09-monitoring-debugging/search-console-api.md`). Every link on the pages this file
started from, and where the skill covers it: `../03-spam-policies-penalties/spam-sources-link-map.md`.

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
- **It looks at behaviour, not only words.** "A low quality page might include the right words and phrases … so our
  language systems wouldn't be able to detect unhelpful pages from content alone. The telltale signs of spam are in
  the behavioral tactics used" (blog.google, "Why keeping spam out of Search is so important", 2020). When reviewers
  find spam that slipped through, Google improves detection "so that we catch the particular case and automatically
  detect many other similar cases overall": one reviewed site can teach the system to catch the sites that look like it.
- **Raters look at the site, not one page.** The Dec 2026 rater guidelines: "Creating an abundance of content with
  little effort or originality with no editing or manual curation is often the defining attribute of spammy
  websites", rated Lowest "when you strongly suspect scaled content abuse after looking at several pages on the
  website", whether or not AI made it.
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
| 2024 | March: **three new policies** (expired domain abuse, scaled content abuse, site reputation abuse) with a spam update and a 45-day core update aimed at "sites created primarily to match very specific search queries"; Google measured **45% less low-quality, unoriginal content** afterwards. Spam updates in June and December |
| 2025 | August spam update (27 days). AI additions to scam systems stop "hundreds of millions" of scammy results a day (May). The European Commission opens an investigation of the site reputation policy; Google defends it (Nov) |
| 2026 | **Five spam updates** (24 Mar, 24 Jun, 18 Aug, 24 Sep, 8 Dec), back button hijacking enforced from 15 June, spam policies cover generative AI responses, site reputation change for the EEA (30 Aug). Dec: scam rings plant fake helpline numbers and hidden PDFs on **compromised third-party subpages**; Search and Safe Browsing detect them in real time. New rater guidelines (10 Dec): fake dates rated Low or Lowest |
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
| **Hacked or injected spam** shown only to Google (cloaking) | Strange titles or languages in results, unknown URLs. Scam rings also plant hidden PDFs and pages with fake helpline numbers on compromised subpages (scams advisory, Dec 2026) | `site:` with spam words and `site:domain filetype:pdf`, Security Issues, URL Inspection rendered HTML |
| **A Google bug** | The drop matches a "Ranking is experiencing an ongoing issue" or serving incident on the dashboard (Oct 2023, Aug 2024, Feb 2026) | `ranking_updates.py`, dashboard history |
| **Reviews system** | Review or "best X" pages fell with no dashboard entry: since Nov 2023 reviews updates are no longer announced | Pages hit are review pages |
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
   For many URLs, the URL Inspection API checks up to 2,000 a day per property; count the results by `verdict`,
   `coverageState`, `pageFetchState` and canonical mismatch (`../09-monitoring-debugging/search-console-api.md`).
5. **Crawling.** Crawl Stats: host status, responses by day (403, 429, 5xx), response time. Check CDN/WAF logs for
   verified Googlebot requests that were challenged or refused.
6. **Brand test** (an industry heuristic, not in Google's documents): search the exact site name and domain. If the
   site is indexed but missing even for its own name, suspect a site-level spam or quality judgement. If it ranks for
   its name but for nothing else, suspect page-level quality or relevance. Where Search Console has the branded
   queries filter (from 21 Feb 2026, enough volume only), compare branded and non-branded impressions before and after.
7. **Footprint.** Before reading pages, measure what the site asks Google to index: count the sitemap URLs by page
   type and language, multiply by the hreflang alternates, and compare with how many pages have something of their
   own (own text, reviews, photos, prices, real demand). `python3 scripts/sitemap_inventory.py <site> --max-files 10
   --check 20` does the counting. Millions of indexable pages and a few hundred with anything of their own is the
   pattern in 20.4c.
8. **Content audit** against the spam policies and the patterns in 20.5, page type by page type. Check for copying the
   way raters do: paste a few sentences from each page type into Google, with and without quotes. If the same text, or
   a light rewrite of it, is on other sites, the page adds nothing.
9. **Decide.** Technical → fix and ask for a recrawl. Manual action → fix every page, then a reconsideration request.
   Algorithmic spam → remove or rework the violating content, then wait months. Core → improve the whole site.
   There is **no reconsideration request for an algorithmic drop**: nothing exists to reconsider.

### 20.4b What real cases look like (Search Central Help Community, Oct–Dec 2026)
These are owners' reports and volunteer Product Expert replies, **not Google statements**. They show the shape of the
problem and are useful for matching symptoms. Threads: https://support.google.com/webmasters/thread/481022447,
…/481059048, …/481080879, …/480741132, …/480943361, …/481019435, …/481070886.

| Case | What happened | What the replies pointed to |
|---|---|---|
| New domain, 866 template pages in its first week, built with an AI assistant from official data | Ranked at positions 5–15 for days; on the day the December 2026 spam update finished, impressions fell from ~3,500 to 40 a day. Pages still indexed; the site no longer showed for its own domain name | 203 county pages restated one facility page each (doorway); 84 thin test pages. Reply: remove or 301 such pages rather than keep them noindexed and linked; "On a one-week-old domain with 800+ templated pages there are very few other signals to balance that pattern, so it stands out more"; expect months |
| Directory of 126,000 firms from public records, launched June | Bulk-indexed in September, about seven weeks of traffic, then a one-day drop with no announced update. Every page Google recrawled after that went to "Crawled – currently not indexed", whatever its content; the indexed count shrank like a remainder | Reply: fits a site-wide quality reassessment of templated pages that add little beyond the public sources (scaled content abuse). Index a smaller set that is clearly better than the sources; check the host firewall (Vercel) for challenges to verified bots |
| Local business moved WordPress → Next.js | Blocked `/_next/static/` in robots.txt and hid content at `opacity: 0` until JS ran; added town pages; drop of 80% on the day the August 2026 spam update finished; no recovery after the technical fix | Reply: keyword stuffing in every H1, and the location pages read as doorway pages |
| Affiliate site built "with substantial AI assistance" | Manual action "Major spam problems", whole site; three reconsideration requests rejected. The owner reports that Google's first rejection cited doorway pages, "maximising search footprint" and insufficient unique value | Reply: removing isolated elements is not enough; ask of each page "if you remove the affiliate links, does the page still offer value?" |
| Several established sites (affiliate, video) | Whole site, including brand queries, gone for about a week, then back within minutes with no change by the owner | Unexplained in the threads; owners suspect a serving problem. Check the dashboard for incidents, keep evidence, and avoid big changes in the first days |

**Signatures to look for**, by our reading of these cases: (1) a new domain with hundreds of template pages published
at once; (2) traffic for weeks, then a one-day fall, often on the day a spam update finishes; (3) pages still
indexed but missing even for the brand name; (4) after the fall, every recrawled page moves to "Crawled – currently
not indexed". Signatures 1–4 together point to a site-wide spam or quality judgement, not a technical fault.

### 20.4c Feed-built sites (our own audit, Dec 2026)
This is **our own audit of one site, not a Google statement**. The site is not named. It is here because it matches
Google's policy wording almost word for word.

A hotel booking site built on one supplier's API, launched October 2026. It had traffic for about a month, then
lost most of its impressions while the site still "worked". What the audit found:
- The sitemaps listed ~3.06 million URLs. ~2.9 million were stay pages whose main text was the supplier feed: the
  same description every other reseller of that supplier shows. Through hreflang, each was also indexable in 35
  more languages: ~105 million URLs.
- ~150,000 city pages, indexed from one stay up (53,000 cities had one stay); paginated A–Z "all hotels" name
  directories; flight route pages with no fares.
- No own reviews and no completed bookings: nothing on a page that the supplier's other resellers do not show too.
- Sitemap `lastmod` came from a database row timestamp that moved on every sync: ~73% of one file's values were
  in the last 14 days.

The Google wording it matches (`docs/essentials/spam-policies.md`): **scaled content abuse**, "Scraping feeds, search
results, or other content to generate many pages (including through automated transformations like synonymizing,
translating, or other obfuscation techniques), where little value is provided to users"; and **thin affiliation**,
pages "part of a program that distributes its content across a network of affiliates without providing additional
value", with "the same or similar content replicated within the same site or across multiple domains or languages".

**Signatures:** (1) footprint ≫ own content: millions of indexable pages, almost none with anything the feed does not
give everyone; (2) translations multiply it, every page × every language; (3) thin place and list pages: a city
page for one stay, A–Z directories, routes with no prices; (4) churned `lastmod`: most values recent on a site
whose content did not change. `scripts/sitemap_inventory.py` measures 1, 2 and 4.

**Fix chosen: tiered indexing.** Index only the items that have something of their own or clear search demand, in
one language. Set the rest to `noindex, follow`: still bookable and linked, but out of the sitemaps and out of
IndexNow. A city page is indexable only above a minimum number of listed stays. `lastmod` changes only when the main
content changes; otherwise leave it out (`build-sitemap.md`: Google uses it only if it is "consistently and
verifiably" accurate). Recovery, if it comes, takes months (20.7).

### 20.5 Patterns in AI-built sites that match the spam policies
These are the shapes the policies and rater guidelines name. They are easy to produce by accident when an AI agent
builds a whole site at once.

| Pattern | Policy or system | Fix |
|---|---|---|
| Hundreds of pages at launch from one template with one word changed (cities, "best X for Y", glossaries, comparisons, tool pages) | Scaled content abuse ("pages that pretend to have answers to popular searches but fail to deliver helpful content", March 2024), doorway abuse, core ranking ("sites created primarily to match very specific search queries") | Keep only pages that give something unique. Merge, noindex or remove the rest |
| Pages built from a supplier, affiliate or partner feed (hotels, products, jobs, listings, flights), multiplied by every language | Scaled content abuse ("Scraping feeds … including through automated transformations like … translating … where little value is provided to users"), thin affiliation ("the same or similar content replicated within the same site or across multiple domains or languages") | Tiered indexing (20.4c): index only items with their own value or clear demand, in one language; the rest `noindex, follow`, kept bookable and linked, out of sitemaps and IndexNow; place pages only above a minimum number of items; `lastmod` only on a real content change |
| "Last updated" dates bumped, or pages re-dated, with no real change | Rater guidelines Dec 2026 §9.4: fake dates rated Low or Lowest | Change the date only when the content really changes |
| Publish dates back-dated by a seed or import script, so a batch of posts written on one day looks like weeks of publishing (often from a "published N days ago" field in demo data), sometimes before the site existed | Rater guidelines Dec 2026 §9.4 (fake dates), helpful content ("changing the date of pages to make them seem fresh" is a search-engine-first sign) | Compare each post's publish date with its database creation date and the site's launch date. Set the publish date to the real first publication; never compute it from an offset |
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
- Change dates or run AI paraphrases over pages and call it an update. The Dec 2026 rater guidelines rate "pages with
  fake dates that trick readers into thinking old content is new" Low or Lowest, and say updating a page often does not
  make it High quality.
- Delete everything and relaunch the same content on a fresh domain.
- File a reconsideration request without a manual action. There is nothing to reconsider.
