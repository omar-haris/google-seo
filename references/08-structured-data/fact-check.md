# Fact check (ClaimReview)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Fact check (ClaimReview)
- Eligibility: several pages with ClaimReview; no mismatch between markup and content; Google News standards (accountability, transparency, readability, no misrepresentation); corrections policy / error reporting; political entities (campaigns, parties, officials) NOT eligible; claims & checks easy to identify; claim attributed to distinct origin; traceable sources & methods with primary-source citations.
- Technical: one ClaimReview per page for single fact check rich result; page has at least summary of check & evaluation; same ClaimReview only on one page (unless variations); aggregators must ensure criteria + public list.
- ClaimReview: claimReviewed (<75 chars), reviewRating (Rating), url (same domain/subdomain; no redirects/short URLs); recommended author (publisher of fact check: name, url), itemReviewed (Claim).
- Claim: appearance or firstAppearance (URL/CreativeWork), author (claim author; omit if none), author.name, author.sameAs (Wikipedia/Wikidata), datePublished.
- Rating: alternateName (text shown, e.g., "False"; meaning first if long), bestRating > worstRating, name (fallback), ratingValue (1 False…5 True suggested scale), worstRating.
