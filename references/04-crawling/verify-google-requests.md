# Verify Google requests

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Verify Google requests
- Reverse DNS masks: common crawlers crawl-***.googlebot.com or geo-crawl-***.geo.googlebot.com (common-crawlers.json); special-case rate-limited-proxy-***.google.com (special-crawlers.json; may or may not respect robots.txt); user-triggered ***.gae.googleusercontent.com or google-proxy-***.google.com (user-triggered-fetchers.json, user-triggered-fetchers-google.json, user-triggered-agents.json).
- Manual: host <IP> → domain must be googlebot.com, google.com, or googleusercontent.com → forward lookup matches IP. Automatic: match IP against published JSON CIDR ranges; general Google IP list for other services.
