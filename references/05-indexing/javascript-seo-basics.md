# JavaScript SEO basics

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## JavaScript SEO basics
- Phases: crawl → render (queue; headless evergreen Chromium; can take longer than seconds) → index. robots.txt-disallowed URLs not fetched or rendered. 200 pages queued for render unless noindex.
- SSR / prerendering still recommended (faster; not all bots run JS).
- Unique titles/meta descriptions (JS can set). Canonical: set in HTML; JS must not change it to a different value.
- Compatible code: feature detection, differential serving, polyfills.
- Meaningful status codes (404, 401, redirects). SPA soft 404 fix: JS redirect to a URL returning 404, or inject noindex.
- Links must be <a href>; use History API, not #fragments, for routing.
- robots meta via JS possible; note: if noindex is in original HTML, Google may skip rendering (so JS can't remove it) [implied: 200 pages with noindex not rendered].
- Long-lived caching: WRS may ignore cache headers → fingerprint filenames (main.2bb85551.js).
- JSON-LD can be injected by JS (test). Web components: shadow DOM flattened; content must be in rendered HTML (use slot). Lazy-load per guidelines.
