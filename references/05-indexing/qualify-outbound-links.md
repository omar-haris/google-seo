# Qualify outbound links

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Qualify outbound links
- rel="sponsored" (ads/paid; nofollow still acceptable), rel="ugc" (comments/forums; can remove for trusted contributors), rel="nofollow" (other untrusted). Multiple values space/comma separated. Generally not followed but may still be crawled via other routes. For own-site URLs use robots.txt disallow; to prevent indexing use noindex (crawlable).
