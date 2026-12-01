# Flexible Sampling (paywalls)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Flexible Sampling (paywalls)
- Metering (monthly preferred over daily; most news publishers 6–10 articles/user/month; start at 10 for search users) and lead-in (show first sentences). Satisfaction degrades when paywalls shown >10% of the time (~3% of audience). Target heavy users with lower allowances.
- Mark paywalled content with structured data (isAccessibleForFree, hasPart cssSelector) to avoid cloaking; JS paywalls shouldn't send full content before entitlement if access must be restricted.
