# Useful robots.txt rules

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Useful robots.txt rules
- Block entire site: User-agent: * / Disallow: / (AdsBot not matched by *; URLs may still be indexed). Allow all: Disallow: (empty). Block directory (trailing /); don't use for private content (file is public & URLs can be indexed). Block single page. Block all except /public/. Allow only one crawler. Block one crawler. Hide from Search but allow Storebot-Google (Shopping). Block all images: User-agent: Googlebot-Image Disallow: / (affects Images & Discover). Block specific image. File types: Disallow: /*.gif$ (URLs with params after won't match $). Multiple UAs per group.
