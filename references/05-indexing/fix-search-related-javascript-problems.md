# Fix Search-related JavaScript problems

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Fix Search-related JavaScript problems
- WRS may skip non-essential resources (analytics/error reporting); client-side analytics don't reflect Googlebot; use Crawl stats report.
- Test with Rich Results Test / URL Inspection (resources, console, rendered DOM); log JS errors via window.onerror.
- SPA soft 404s: JS redirect to /not-found (server 404) or inject noindex.
- Googlebot DECLINES permission requests (camera, geolocation etc.) — content must be accessible without.
- No URL fragments for views (AJAX crawling scheme deprecated 2015) → History API.
- No state persistence: localStorage, sessionStorage, cookies cleared across page loads.
- Content fingerprinting for caching; feature detection & polyfills (Googlebot lacks WebGL e.g.); HTTP only — no WebSockets/WebRTC for content (provide HTTP fallback).
- Web components: use <slot>; check rendered HTML.
- JS paywalls that ship full content then hide it are unreliable; only serve full content after subscription confirmed.
