# Product snippet

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Product snippet
- Technical: pages focused on a single product (or variants of one product) — not category lists; multi-currency → distinct URL per currency; Car needs both Car & Product types; pros/cons only for EDITORIAL review pages (not merchant pages or customer reviews); merchants put Product markup in initial HTML; JS-generated markup makes Shopping crawls less frequent/reliable — ensure server capacity.
- Content: no promotion of widely prohibited/regulated goods facilitating harm.
- Required: name + one of review / aggregateRating / offers.
- Review: author name valid Person/Team (not "50% off on Black Friday"); positiveNotes / negativeNotes (ItemList of ListItem name + position; ≥2 statements total) for editorial reviews.
- Offer: price or priceSpecification.price (0 for free), availability (BackOrder, Discontinued, InStock, InStoreOnly, LimitedAvailability, OnlineOnly, OutOfStock, PreOrder, PreSale, SoldOut; short names OK), priceCurrency (recommended for snippets; required for merchant listings), priceValidUntil (snippet may not show if past). Price drop requires Offer (not AggregateOffer).
- UnitPriceSpecification: price, priceCurrency.
- AggregateOffer: lowPrice (dot decimal), highPrice, offerCount, priceCurrency.
- Search Console: Merchant listings report vs Product snippets report.
