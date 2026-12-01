# Organization

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Organization
- On home page or single about page (not every page). Most specific subtype (OnlineStore, LocalBusiness subtypes...). No required properties.
- Recommended: address (PostalAddress: addressCountry ISO 3166-1 alpha-2, addressLocality, addressRegion, postalCode, streetAddress), alternateName, contactPoint (ContactPoint email, telephone with country/area code), description, duns (prefer iso6523Code 0060:), email, foundingDate, globalLocationNumber, hasMerchantReturnPolicy, hasMemberProgram, hasShippingService, iso6523Code (ICD prefixes 0060 DUNS, 0088 GLN, 0199 LEI), legalName, leiCode (prefer iso6523Code 0199:), logo (≥112x112 px, crawlable, supported format, looks right on white background; ImageObject needs contentUrl/url), naics, name (same as site name), numberOfEmployees (QuantitativeValue value or min/max), sameAs (social/Wikipedia profiles), taxID (matches address country), telephone, url, vatID (trust signal).
