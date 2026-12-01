# Explicit content & SafeSearch

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Explicit content & SafeSearch
- SafeSearch filters: explicit sexual content, nudity, photo-realistic sex toys, sex-oriented dating/escort, violence/gore, links to explicit content; allows EDSA (educational, documentary, scientific, artistic) value. Query understanding reduces unwanted exposure even with SafeSearch off/blur. CSAM always removed; site demotions for significant CSAM or non-consensual explicit removals.
- Best practices: moderation & publisher verification; proactive CSAM detection (hash matching, classifiers); allow Google to fetch video files (else demoted/filtered); let Googlebot bypass age gate (verify Googlebot); group explicit pages on separate domain/subdomain; metadata: <meta name="rating" content="adult"> (or RTA label) or HTTP header; video sitemap <video:family_friendly>no</video:family_friendly> only for explicit; Shopping: adult attribute in MC or hasAdultConsideration (doesn't affect organic).
