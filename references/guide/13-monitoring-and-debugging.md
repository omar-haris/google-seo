# Monitoring and debugging
### 13.1 Search Console
- Verify the site. You don't need to check daily (you'll get email alerts); review monthly or after changes.
- Key reports and tools: Performance (16 months; queries, pages, countries, devices, search appearance, the Generative AI report, Discover); Page Indexing; URL Inspection (live test, request indexing with a quota); Sitemaps; Crawl Stats; robots.txt report; Core Web Vitals; HTTPS; Rich result status reports; Video indexing; Manual Actions; Security Issues; Removals; Change of Address. Search Console data uses Pacific Time.
- Search Console counts clicks; Google Analytics counts sessions. They won't match because of tagging gaps, consent, timezone, attribution, canonical-only reporting, PDFs and bot filtering. Compare trends, not totals. Use Looker Studio and BigQuery exports.
- Google traffic is identified by the referer `https://www.google.<tld>/` (origin only) or the Android app referer. It can be blank because of privacy settings.
- **Platform properties**: TikTok, Instagram, X and YouTube accounts can be added to Search Console. **Property groups** show a site and its channels in one view.
- **Generative AI data**: the generative AI performance reports show impressions, clicks and CTR for AI Overviews, AI Mode and Discover AI features. The Insights report groups AI queries into query groups with an impression share. In the API, `searchanalytics.query` with `"scope": "generativeAi"` returns the same data (from 18 May 2026; no position or query dimension). Platform properties work in the API with a `sc-creator-profile:` `siteUrl`. UK clicks from AI features arrive with `googsrc=ai-uk`.

### 13.2 Debugging a traffic drop
1. Check the Search Console Data Anomalies page and the Search Status Dashboard (algorithm updates). `python3 scripts/ranking_updates.py --near <first day of the drop>` lists the updates around that date. A new site that gained and then lost almost everything: follow the triage in `20-spam-detection-and-sudden-drops.md`. To check many URLs or compare branded and non-branded queries in bulk, use the Search Console API (`../09-monitoring-debugging/search-console-api.md`: URL Inspection API up to 2,000 URLs a day per property; `brandedClassification` filter).
2. Look at the shape of the drop. Site-wide and sharp suggests a technical issue, a manual action or security. Gradual or page-level suggests a misplaced noindex. Seasonal suggests changing interest (check Google Trends).
3. If impressions dropped too, look for a ranking, indexing or demand problem. If impressions are stable but clicks fell, look at the title and snippet, or competitors' rich results or SERP features.
4. Compare 16 months, and the last 3 months against the previous 3 months and the same period last year. Split by query, page, country, device and search type. Sort the pages table by click difference.
5. Check the Page Indexing, Crawl Stats, Manual Actions and Security Issues reports.
6. Small position drops (2→4) need no drastic changes. Large drops (top 10→29) call for a site-wide self-assessment.

### 13.3 Core updates
- Several broad updates a year; they don't target individual sites. A page dropping doesn't necessarily mean it's bad (think of a top-20 restaurant list being reshuffled).
- Wait until the update **finishes**, plus **at least 1 week**, then compare.
- **Avoid quick fixes.** Improve content meaningfully. Delete content only as a last resort; if you're deleting whole sections, they were probably made for search engines first.
- Recovery takes days to months, and sometimes needs the next core update; smaller unannounced updates also happen.
- Give feedback with the Search Console "Submit Feedback" button and a hashtag such as `#NovemberCoreUpdate2026`.

### 13.4 Ranking principles and systems
**Principles** (from Google's "Our principles for ranking results" page and How Search Works):
- Users come first.
- The same systems and quality standards apply to every result type (web listings, AI Overviews, carousels, images), with no preferential treatment.
- No manual ranking changes, except for legal obligations or content policies.
- Every change is tested rigorously, using usefulness measurements and quality-rater evaluations (Honest Results Policy).
- Buying ads has no effect on organic ranking.
- **How signals combine**:
  - *Meaning*: query intent, synonyms, language, local intent, freshness for news.
  - *Relevance*: query words in headings and body, related content such as images and lists, and aggregated anonymised interaction data.
  - *Quality*: expertise, authoritativeness and trust, including whether prominent sites link to or cite the page.
  - *Usability*: when other signals are roughly equal, the faster, mobile-friendly page can win.
  - *Context*: location, search history and settings.
  - Weights change by query. For example, freshness matters more for news than for definitions.

**Active systems**: BERT; crisis information; deduplication; exact match domain; freshness (query deserves freshness); link analysis/PageRank; local news; MUM (limited uses); neural matching; original content; removal-based demotions; passage ranking; RankBrain; reliable information; reviews; **site diversity (usually ≤2 results per site; subdomains count as the same site)**; spam detection (SpamBrain).

Retired into the core systems: Helpful Content (2024), Panda, Penguin, Hummingbird.

Ranking works at page level, with some site-wide signals. Google makes no manual ranking changes except for legal reasons or content policies.

### 13.5 Tools and operators
- **Operators**: `site:` (not exhaustive and unranked without a query; useful for spotting spam, e.g. `site:example.com casino`), `filetype:`, and in Google Images `src:` (finds hotlinking) and `imagesize:WxH`.
- **Google Trends**: Explore (compare up to 5 topics) and Trending now. Use it for keyword research (rising terms), content calendars (publish before seasonal peaks; analyse each country separately), industry benchmarking, and brand sentiment.
- **Bubble chart** (CTR against average position, bubble size = clicks): the biggest opportunity is **high CTR with a low position**. A top position with low CTR suggests SERP features, competitors' rich results, or an answer already given in the SERP.

### 13.6 Security and abuse
- **Hacked sites**: check `site:` for pages you didn't create, the Security Issues report, and logs (look for `=http:` parameters). Patch the CMS, plugins and OS. Use SSH or SFTP. Check for XSS and SQL injection. Avoid open directories.
- **Malware and unwanted software**: be clear about what you install, allow easy uninstall, don't suppress browser or OS dialogs, and change Chrome settings only through its APIs. After fixing, request a review. Repeat offenders can't request a review for 30 days.
- **Social engineering**: phishing, fake support, deceptive ads and unlabelled third-party services all trigger warnings. Audit the ad networks you run. Third-party services must show their own brand and their relationship to you.
- **Preventing UGC spam**: publish an abuse policy; detect spam patterns; build reputation, and noindex new users' posts until they earn it; add `ugc` or `nofollow` to user links; moderate; use blocklists and reCAPTCHA; **noindex user-generated, shareable or utility pages by default**; monitor for indexing spikes.

### 13.7 Feedback and disputes
Manual action reconsideration; counterfeit appeals; SafeSearch review (wait 2–3 months after fixing); DMCA counter notices; UK CMA indexing appeal (from 17 Dec 2026); EU DMA Article 6(12). Report spam through the spam report form.
