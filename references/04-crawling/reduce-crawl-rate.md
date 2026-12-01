# Reduce crawl rate

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Reduce crawl rate
- Causes of spikes: faceted navigation/sort/filter, calendars, Dynamic Search Ad targets; check logs & host.
- Emergency (hours to 1–2 days): return 500, 503, or 429 → crawl rate reduced across whole hostname; rises again automatically. Retry-After header (seconds or HTTP date) with 503/429.
- Otherwise file special request (can't request increases; takes days).
