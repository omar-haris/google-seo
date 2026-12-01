# Canonicalization

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Canonicalization
- Duplicate sources: region variants, device variants, protocol (http/https), sort/filter functions, accidental (demo/staging).
- Google clusters by primary content, picks most complete/useful as canonical; canonical crawled more; duplicates less. Signals: HTTPS, redirects, sitemap, rel=canonical. Preference is a HINT not rule.
- Translated pages are duplicates only if main content same language (only boilerplate translated). Same-language regional variants: canonical + hreflang.
- Canonical is main source for content/quality evaluation; results may show a duplicate better suited (e.g., mobile).
