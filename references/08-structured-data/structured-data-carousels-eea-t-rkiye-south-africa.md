# Structured data carousels (beta) — EEA, Türkiye, South Africa

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Structured data carousels (beta) — EEA, Türkiye, South Africa
- ItemList on a SUMMARY/category page with ≥3 entities linking to separate detail pages on same domain (no anchor-only all-in-one pages); mark up all items; paginated → ItemList per page; infinite scroll → initially loaded items. Order in markup = tile order.
- itemListElement (ListItem) with position (1-based) and item of LocalBusiness subtype (Restaurant, Hotel, VacationRental…), Product, or Event.
- Common required: image (no logos; crawlable; ≥50K pixels; 16x9, 4x3, 1x1 recommended), name, url (unique canonical detail URLs, same domain/sub/super domain).
- Recommended: aggregateRating (ratingValue, ratingCount, bestRating; dot decimal). LocalBusiness: amenityFeature (LodgingBusiness only; LocationFeatureSpecification), priceRange (<12 chars, "$$" or "$-$$"), servesCuisine (restaurants). Product/Event: offers Offer (price, priceCurrency) or AggregateOffer (lowPrice, highPrice, priceCurrency); ISO 4217; default USD; free event price 0.
- Generic types allowed but recommended properties need specific types; extra fields allowed.
- Interest forms per vertical; South Africa form.
