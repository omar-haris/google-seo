# How Search works

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## How Search works
- Google doesn't accept payment to crawl more or rank higher; no guarantee.
- 3 stages: crawling (URL discovery via links, sitemaps; Googlebot algorithmic; slows on HTTP 500s; renders with recent Chrome), indexing (analyze text, title, alt, media; clustering & canonical selection; signals: language, country, usability; not guaranteed), serving (hundreds of factors incl. location, language, device).
- Crawl issues: server problems, network, robots.txt. Index issues: low quality, robots meta, design. Indexed-but-not-shown: irrelevant, low quality, robots meta preventing serving.
