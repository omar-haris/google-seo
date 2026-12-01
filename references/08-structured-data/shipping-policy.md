# Shipping policy (ShippingService under Organization via hasShippingService)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Shipping policy (ShippingService under Organization via hasShippingService)
- Single policy page; product-specific via OfferShippingDetails under Offer.
- ShippingService: shippingConditions (required ShippingConditions), name, description, fulfillmentType (FulfillmentTypeDelivery default; FulfillmentTypeCollectionPoint), handlingTime (ServicePeriod: businessDays, cutoffTime with timezone, duration QuantitativeValue value or min/maxValue, unitCode DAY/d), validForMemberTier (member shipping benefits; must also have a non-member service).
- ShippingConditions (no destination = worldwide): doesNotShip, numItems (QuantitativeValue range; unitCode H87 optional), orderValue (MonetaryAmount min/max, currency), shippingDestination & shippingOrigin (DefinedRegion: addressCountry, addressRegion ISO 3166-2 OR postalCode (AU, CA, US)), seasonalOverride (OpeningHoursSpecification validFrom/validThrough), shippingRate (MonetaryAmount value (0 = free) or maxValue + currency; or ShippingRateSettings orderPercentage / weightPercentage 0–1), transitTime (ServicePeriod businessDays, duration), weight (QuantitativeValue min/max, unitCode LBR or KGM).
- Precedence: Content API (account shipping) > Merchant Center/Search Console > product-level markup > organization-level markup.
