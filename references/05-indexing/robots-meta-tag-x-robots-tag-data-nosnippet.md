# Robots meta tag / X-Robots-Tag / data-nosnippet

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Robots meta tag / X-Robots-Tag / data-nosnippet
- Only read if page crawlable. name="robots" applies to search crawlers; AdsBot needs own rule. Google tokens in meta: googlebot (text results), googlebot-news. Name/content case-insensitive. Meta robots in <body> also respected.
- X-Robots-Tag HTTP header for non-HTML (PDF, images, video); multiple headers or comma lists; optional UA prefix (googlebot: noindex).
- Conflicts → most restrictive. Multiple crawlers → sum of negative rules.
- Rules: all (default); noindex; nofollow; none (= noindex, nofollow); nosnippet (no text snippet or video preview; applies to web, Images, Discover, AI Overviews, AI Mode; prevents direct input to AI Overviews/AI Mode; static thumbnail may show); indexifembedded (with noindex, allows indexing when iframed); max-snippet:[n] (0 = nosnippet, -1 = no limit; also limits AI direct input; doesn't override structured data/license permissions); max-image-preview: none|standard|large; max-video-preview:[s] (0 static image, -1 unlimited); notranslate; noimageindex; unavailable_after:[date] (RFC 822/850/ISO 8601; crawl rate drops after).
- IGNORED: noarchive (cache feature gone), nocache, nositelinkssearchbox.
- data-nosnippet on span, div, section (boolean); valid HTML; don't add/remove via JS on existing nodes (include when creating); wrap custom elements.
- Structured data not limited by robots preview rules, except article.description / creative work description (governed by max-snippet). Structured data inside data-nosnippet still usable. Control SD by editing the markup.
- X-Robots-Tag via Apache .htaccess/httpd.conf (FilesMatch) or NGINX location blocks, e.g., noindex,nofollow for all PDFs; noindex for images.
- robots.txt-disallowed URLs → meta/header rules never seen. If you need noindex obeyed, DON'T disallow crawling.
