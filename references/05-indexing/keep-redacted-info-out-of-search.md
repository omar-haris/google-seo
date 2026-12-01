# Keep redacted info out of Search

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Keep redacted info out of Search
- Tiny fonts, matching colors, overlay images, black rectangles DON'T redact (OCR, screen readers, change history, uncropped originals, metadata).
- Crop/remove before embedding; flatten to PNG/WebP; remove metadata; use proper redaction tools; check document metadata; avoid emails/names in URLs (use hashes) — robots-blocked URLs can still be indexed; authentication + noindex login page; verify site in SC.
- If leaked: remove live doc; Removals tool (URL prefix; <1 day for verified sites); host properly redacted doc at NEW URL; ask other hosts to remove / use Outdated Content tool; let removals expire (~6 months or after recrawl).
