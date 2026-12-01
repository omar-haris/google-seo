# Product variants (ProductGroup)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Product variants (ProductGroup)
- Approaches: single-page (variants selectable via query params, e.g., /coat?size=small&color=green) or multi-page (variants on different pages). Variants nested via hasVariant (recommended, compact) or separate with isVariantOf.
- ProductGroup holds common props (name, description, brand, pattern, material, audience, aggregateRating, review), variesBy (https://schema.org/color, size, suggestedAge, suggestedGender, material, pattern), productGroupID (parent sku), url (single-page only; no variant selectors).
- Variant Products: more specific name/description, unique ID (sku/gtin), inProductGroupWithID, own offers & URL.
- Technical: unique IDs per variant and product group; still include merchant listing required props; single-page → one canonical URL for ProductGroup; multi-page → full self-contained markup per page (no off-page ProductGroup reference; variants on other pages referenced with url only; ProductGroup without canonical URL); each variant preselectable by distinct URL; initial HTML preferred; JS markup caveat.
