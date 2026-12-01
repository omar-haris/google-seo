# Locale-adaptive pages

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Locale-adaptive pages
- Googlebot mostly US IPs, no Accept-Language → may not see all locales. Geo-distributed crawling exists: treat Googlebot like users from its apparent country. Same UA string for all; verify with reverse DNS; apply robots rules consistently across locales.
