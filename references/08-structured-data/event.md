# Event

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Event
- Options: third-party ticketing/social platforms; CMS plugin; direct structured data. Available regions/languages: English (broadly), Brazil (Portuguese), Canada, Germany, India, Latin America (Spanish), Spain, UK, etc.
- Technical: schema.org Event types; each event unique URL (leaf page) with markup; pages focused on a single event; multi-day: start & end dates; separate performances with separate tickets → separate Events.
- Content: accurate name, start date, location; NOT events: trip packages, short-term promotions ("buy now", "50% off"), business hours, coupons; must be bookable by general public (no membership/invite-only); no minors' school on-premise spectator events; no virtual-only events (physical location required).
- Dates: ISO 8601 with UTC offset (e.g., 2019-07-20T17:00:00-07:00); multi-day specify both; all-day → date only; unknown start hour → date only; midnight values often wrong.
- Required: location (Place with address PostalAddress full street address, name), name (event title; not venue, no promo/prices/URLs/performers; not just "Concert"), startDate.
- Recommended: description (event details, not site features), endDate, eventStatus (EventScheduled default, EventCancelled — keep all other props incl. startDate; EventPostponed — keep original startDate until known; EventRescheduled — update dates + previousStartDate), image (1920 px wide; 16x9/4x3/1x1), location.name (venue, not city unless city-wide), offers (one per ticket type: availability InStock/SoldOut/PreOrder, price incl fees (0 if free), priceCurrency, validFrom, url — direct ticket purchase page, crawlable), organizer (name, url), performer (PerformingGroup/Person name), previousStartDate (requires eventStatus EventRescheduled).
- Address best practices: multi-street → starting point; no defined location → city; multiple simultaneous locations → separate events.
- Troubleshoot: location missing (fix address fields; location.name not containing address); not shown as ticket option (offers.url); wrong time (timezone offset; midnight).
