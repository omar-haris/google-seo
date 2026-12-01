# Crawl budget (large sites)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Crawl budget (large sites)
- For: 1M+ pages changing weekly; 10K+ pages changing daily; many "Discovered – currently not indexed". Otherwise just keep sitemaps updated & check Page Indexing.
- Site = hostname (separate budgets per subdomain). Budget = crawl capacity limit (hostload; conservative default; rises with stable fast responses; drops with latency, 5xx, 429) + crawl demand (per crawler; for Googlebot: perceived inventory (most controllable), popularity, staleness; site moves raise demand).
- Best practices: manage URL inventory (consolidate duplicates; robots.txt-block unimportant pages like duplicate infinite scroll/sort versions; DON'T use noindex for crawl savings — still fetched; don't use robots.txt to temporarily reallocate budget); 404/410 for removed pages (blocked URLs stay in queue longer); eliminate soft 404s; up-to-date sitemaps with lastmod; avoid long redirect chains; fast loading; support 304 Not Modified; debug availability.
- More budget: add server resources (Hostload exceeded) or improve content quality/value for the target product (popularity, user value, uniqueness, serving capacity).
