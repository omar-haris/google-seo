# Lazy-loading

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Lazy-loading
- Load when visible in viewport: native loading="lazy", IntersectionObserver (+ polyfill), libraries. Don't rely on scroll/click (Google doesn't interact). Don't lazy-load above-the-fold content.
- Infinite scroll: each chunk has persistent unique URL; stable content per URL (?page=12, not ?date=yesterday); link sequentially; update URL with History API as chunks become primary. Test: img/video src present in rendered HTML.
