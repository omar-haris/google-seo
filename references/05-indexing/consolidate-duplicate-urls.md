# Consolidate duplicate URLs (canonical)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Consolidate duplicate URLs (canonical)
- Signal strength: redirects (strong) > rel=canonical (strong) > sitemap inclusion (weak). Stack them. None required.
- Reasons: choose URL shown, consolidate link signals, simplify metrics, save crawl.
- Rules: don't use robots.txt or URL removal tool for canonicalization; don't give conflicting canonicals across methods; no URL fragments as canonical; self-referential canonical; don't use noindex to pick canonical within site; hreflang → canonical in same language; link internally to canonical; JS: set canonical in HTML source and don't change it with JS (or set only via JS if can't in HTML).
- rel=canonical with hreflang/lang/media/type attributes ignored for canonicalization. Choose element OR header, not both. Absolute URLs. Only in <head>; head must be valid. Header (RFC5988) for PDFs etc., web search only.
- Separate mobile URL: rel=alternate media on desktop, canonical on mobile.
- Redirects: when deprecating duplicates; server-side fastest.
- Other signals: HTTPS preferred unless invalid cert, insecure deps (non-image), redirect to HTTP, canonical to HTTP. Enforce with redirects, canonical, HSTS. Bad certs / HTTPS→HTTP redirects strongly favor HTTP (HSTS can't override). Don't list HTTP in sitemaps/hreflang. Cert must match host. URLs in hreflang clusters preferred as canonicals.
