# News sitemaps (ns http://www.google.com/schemas/sitemap-news/0.9)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## News sitemaps (ns http://www.google.com/schemas/sitemap-news/0.9)
- Update same sitemap as articles publish (don't create new per update). Only articles from last 2 DAYS; remove old URLs or <news:news> metadata; empty sitemap warning harmless.
- ≤1,000 <news:news> per sitemap; one per <url>. Required: news:news, news:publication (one), news:name (exactly matches name on news.google.com minus parentheses), news:language (ISO 639; zh-cn / zh-tw), news:publication_date (W3C; original publish time, not when added), news:title (as on site; no author/publication/date).
