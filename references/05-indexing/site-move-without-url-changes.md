# Site move without URL changes (hosting/CDN change)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Site move without URL changes (hosting/CDN change)
- Prepare & test new infrastructure (IP-restricted or temp hostname like beta.example.com with noindex); verify Googlebot access with URL Inspection; lower DNS TTL (a few hours) ≥1 week before; keep SC verification (HTML file, meta tag, GA) on new host.
- Move: remove temporary crawl blocks; update DNS. Monitor old/new server logs, global DNS propagation, Index coverage. Crawl rate dips then rises (maybe above previous). Shut down old host when traffic is zero.
