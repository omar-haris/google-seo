# Meta tags & attributes Google supports (special-tags)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Meta tags & attributes Google supports (special-tags)
- description; robots / googlebot (most restrictive wins; default index,follow; X-Robots-Tag header for non-HTML); googlebot notranslate; google nopagereadaloud; google-site-verification (case-sensitive values); Content-Type/charset (quote content; UTF-8); refresh (use server 301 instead); viewport (signals mobile-friendly); rating=adult (SafeSearch).
- Attributes: src/href for discovery; rel qualifiers for links; data-nosnippet on div/span/section.
- head must be valid HTML; letter case unimportant except site-verification; avoid JS injecting/changing meta tags (test if necessary).
- UNSUPPORTED/ignored: meta keywords; lang attribute (language detected from text); rel=next/prev (no longer used); nositelinkssearchbox (sitelinks search box feature gone).
