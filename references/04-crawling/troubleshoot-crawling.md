# Troubleshoot crawling

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Troubleshoot crawling
- Steps: availability issues; uncrawled important pages; update speed; crawl efficiency; overcrawling.
- Crawl Stats report (Host availability graph, red limit line); URL Inspection "Hostload exceeded". Availability fixes don't raise crawl budget but remove limits; increase server capacity for a month & observe.
- New pages take several days; Google typically indexes in 3+ days; same-day only for news/time-sensitive. Check server logs for Googlebot hits.
- Do: news sitemap; <lastmod>; crawlable URLs & <a> links; mobile version must have same links as desktop (mobile-first) or include in sitemap.
- Avoid: resubmitting unchanged sitemap multiple times/day; expecting all sitemap URLs crawled; listing URLs you don't want in Search.
- Efficiency: robots-block large non-critical resources (decorative images only); fast pages (response + render time); avoid long redirect chains. Speed alone won't make Google crawl low-quality content.
- Conditional requests: If-Modified-Since / If-None-Match supported; can return 304 with no body to any Googlebot request if unchanged.
- Hide unwanted URLs: faceted nav & session IDs, duplicates, soft 404s, hacked pages, infinite spaces/proxies, low quality/spam, cart/infinite scroll/action pages. Same URL for shared resources. DON'T toggle robots.txt or rotate sitemaps to reallocate crawl budget.
