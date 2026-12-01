# HTTP status codes and Google

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## HTTP status codes and Google
- 2xx: content passed to indexing (not guaranteed); error-like content → soft 404. 200 success; 201/202 wait limited time then pass; 204 no content → nothing to process.
- 3xx: crawlers follow up to 10 hops (Inspection tools don't follow redirects); content of redirecting URL ignored. 301 & 308 = strong signal target should be processed (canonical); 302, 303, 307 = weak signal. 304 = content same as last crawl (signals may be recalculated). Use semantically correct codes for other clients.
- 4xx (except 429): content not used; indexed URLs removed; new 404s not processed; crawl frequency gradually decreases; don't use 401/403 to limit crawl rate (no effect). 400, 401, 403, 404, 410, 411 treated same.
- 429 & 5xx (500, 502, 503): server overloaded → crawl slows (proportional to number of erroring URLs); indexed URLs preserved for a while then dropped if persistent; crawl rate increases again after 2xx returns.
