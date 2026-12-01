# Prevent images appearing

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Prevent images appearing
- Emergency: Removals tool (resurfaces after expiry unless blocked/removed).
- Non-emergency: robots.txt Disallow on image host (User-agent: Googlebot-Image → Google Images only; Googlebot → all Google searches; * wildcards, e.g., Disallow: /*.jpg$ ; Disallow: / for all images) OR noindex X-Robots-Tag on image responses (must allow crawling). Not both. CDN without control → delete images.
- noimageindex on page blocks images embedded there, but they can be indexed via other pages; X-Robots-Tag noindex blocks everywhere.
