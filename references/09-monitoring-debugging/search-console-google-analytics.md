# Search Console + Google Analytics

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Search Console + Google Analytics
- Most comparable: SC Clicks vs GA Sessions. Looker Studio template; GA filter source=google medium=organic; match country/device filters.
- Metrics: sessions, engagement rate (key event, >10s, or ≥2 pageviews), returning users, clicks, CTR.
- SC = source of truth for Search performance; GA = on-site behavior. GA reports: Traffic acquisition, Landing page (google/organic).
- Discrepancy reasons: GA implementation gaps, consent/cookies, timezone (SC uses Pacific Time), attribution models, SC reports canonical URLs only, traffic breakdowns differ (web/image/video/news/Discover), non-HTML (PDF) included in SC, bot filtering (GA excludes known bots). Small discrepancies normal; trends should match.
- Tools: connect SC to GA, Site Kit (WordPress), bulk export to BigQuery + GA BigQuery export.
