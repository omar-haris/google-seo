# Faceted navigation

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Faceted navigation
- Parameter-based facets create infinite URL spaces → overcrawling, slower discovery.
- If not needed indexed: robots.txt disallow facet params (e.g., disallow: /*?*color= ; allow: /*?products=all$) and allow item pages + unfiltered listing; or use URL fragments (#) for filters (no crawl impact). Weaker: rel=canonical to unfiltered version; rel=nofollow on ALL anchors to filtered pages.
- If needed indexed: standard & separator (not , ; []); consistent filter order in paths, no duplicate filters; return HTTP 404 for empty/nonsensical/duplicate filter combos & nonexistent pagination (not redirect to common error page); SPA best practices.
