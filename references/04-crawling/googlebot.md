# Googlebot

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Googlebot
- Googlebot Smartphone (majority) & Desktop; same robots.txt token — can't target separately.
- Typically ≤ once every few seconds per site on average.
- FILE SIZE LIMITS: first 2MB of supported file types (uncompressed), first 64MB of PDFs; each resource (CSS/JS) fetched separately with same limit; content beyond cutoff ignored. Other crawlers (Video, Image) differ.
- US IPs: Pacific Time.
- Secret URLs leak via referrers. robots.txt → no crawl (URL may still appear); noindex → no index; password → no access. Blocking Googlebot affects Search, Discover, Images, Video, News.
- Verify Googlebot via reverse DNS or published IP ranges (UA often spoofed).
