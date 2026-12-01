# General structured data guidelines (policies)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## General structured data guidelines (policies)
- Must comply with Content policies & spam policies. Structured data manual action → loses rich result eligibility only (no web ranking effect). Not guaranteed to show (algorithm tailors; not representative/misleading; errors RRT missed; hidden content; guideline violations).
- Technical: JSON-LD/Microdata/RDFa; don't block SD pages (robots.txt, noindex, access control).
- Quality: follow spam policies; up-to-date (expired time-sensitive content not shown); original content; DON'T mark up content not visible to readers; no irrelevant/misleading markup (fake reviews); no impersonation/misrepresenting ownership/affiliation/purpose; feature-specific content policies (e.g., job posting policies).
- Relevance: true representation (not live streams as local events; woodworking instructions as recipes).
- Completeness: all required props; more recommended = better (salaries, genuine user reviews — non-user reviews may cause manual action).
- Location: on the described page; same SD on all duplicate pages, not only canonical.
- Specificity: most specific schema.org type/properties.
- Images: relevant to page; crawlable & indexable URLs.
- Multiple items: nest (main item + nested) or separate items linked with @id; include main-type markup reflecting page's focus (Recipe plus Video plus Review); mark up all visible reviews, not a subset.
