# Mobile-first indexing

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Mobile-first indexing
- Mobile version crawled with smartphone agent used for indexing & ranking. Mobile version not required but strongly recommended.
- Configs: responsive (recommended), dynamic serving (Vary: User-Agent), separate URLs (m-dot; Vary + redirects).
- Same robots meta on mobile & desktop (no noindex/nofollow on mobile); don't block mobile resources.
- Same content (accordions/tabs fine); less mobile content → traffic loss. Same headings, title, meta description.
- Same structured data (prioritize Breadcrumb, Product, VideoObject); mobile URLs in mobile SD; Data Highlighter trained on mobile.
- Ads: Better Ads Standard; avoid ads dominating top.
- Images: supported formats (no .jpg in <image> inside inline SVG); no changing URLs; same alt text, titles, captions, filenames; high quality.
- Videos: stable URLs, supported tags, same SD, easy to find position.
- Separate URLs extras: same error status; no URL fragments; no many-to-one redirects (e.g., to mobile home); verify both in SC; hreflang mobile→mobile, desktop→desktop; same robots.txt; desktop is canonical, mobile = rel=alternate media="only screen and (max-width: 640px)", mobile canonical → desktop.
- Errors list: missing SD, noindex, missing/blocked/low-quality images, missing alt, missing title/meta description, mobile error page, anchor fragment, robots-blocked mobile page, duplicate mobile target, desktop→mobile home redirect, page quality (ads/content), video issues (lazy-load requiring interaction not loaded), hostload capacity.
- Don't lazy-load primary content on user interaction (swipe/click/type) — Google won't trigger it.
