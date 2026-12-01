# Debugging Search traffic drops

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Debugging Search traffic drops
- Causes: algorithmic (core) update, technical issues (site-wide sharp vs page-level slow e.g. misplaced noindex), security (malware/phishing warnings), spam (manual actions / automated), seasonality & changing interests, site moves (medium site: few weeks; larger longer), reporting glitch (check Data Anomalies page).
- Algorithmic: small position drop (2→4) → avoid radical changes; large drop (top10→29) → self-assess WHOLE site for helpful/reliable/people-first; recovery can take months; reassess after a few weeks.
- Reports: Crawl stats, Page indexing, Security issues, Manual actions, URL Inspection.
- Pattern: impressions & clicks both drop → causes above; impressions stable but clicks drop → title/snippet weaker or competitors' rich results.
- Performance report: 16 months range (API/bulk export for longer); compare last 3 months vs previous / YoY across queries, pages, countries, devices, search appearance; search type (web/image/video/news); avg position less important than impressions/clicks; Pages table sorted by Clicks Difference; site-wide → Page indexing; group → URL Inspection.
- Google Trends for seasonality (turkey Nov), changing interests; top queries in region; rising related queries.
