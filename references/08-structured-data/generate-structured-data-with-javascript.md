# Generate structured data with JavaScript

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Generate structured data with JavaScript
- Google Tag Manager Custom HTML tag with JSON-LD; use GTM variables to pull values from page (avoid duplicating data → mismatch).
- Custom JS fetching/injecting JSON-LD script into DOM; Google processes SD present in rendered DOM. SSR output also fine.
- Test with Rich Results Test URL input (not code input — CORS limits); unsupported types → check rendered HTML.
