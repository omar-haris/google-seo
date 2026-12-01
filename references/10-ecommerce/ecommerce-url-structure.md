# Ecommerce URL structure

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Ecommerce URL structure
- Problems: fragments for different content (Google ignores #); multiple URLs for same content (crawl waste); ever-changing values like timestamps (infinite space).
- Best practices: minimize alternate URLs; consistent case; unique URL per paginated page; descriptive words (/product/black-t-shirt-with-a-white-collar not /product/3243); ?key=value not ?value; don't repeat parameters (?type=candy,sweet); don't internally link temporary params (session IDs, tracking, location=nearby, current time).
- Variants: separate URL per variant (path /t-shirt/green or param ?color=green); if optional params, canonical = URL without param.
- Same URL in internal links, sitemaps, canonicals (consistent ?page=1 inclusion/exclusion); self-referencing canonical on indexable pages; variant pages may canonicalize to canonical product (MC canonical_link); <a href> links not JS navigation; meaningful anchor text; noindex empty categories or 404 if auto-removed.
