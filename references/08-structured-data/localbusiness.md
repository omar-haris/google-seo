# LocalBusiness

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## LocalBusiness
- Knowledge panel details; can place on any page (ideally the location page). Most specific subtype (Restaurant, Dentist…); multiple types as array (additionalType not supported).
- Required: address (PostalAddress; as many fields as possible), name.
- Recommended: aggregateRating & review (ONLY for sites capturing reviews about OTHER local businesses), department (nested LocalBusiness; "{store} {department}" naming unless branded), geo (latitude/longitude ≥5 decimal places), menu (food), openingHoursSpecification (dayOfWeek, opens, closes hh:mm:ss, validFrom/validThrough seasonal; 24h = 00:00–23:59; closed all day = opens/closes 00:00; past midnight in single spec), priceRange (<100 chars), servesCuisine, telephone (with country & area code), url (location page).
- Restaurant carousel limited to small set of providers (interest form).
