# Multi-regional & multilingual sites

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Multi-regional & multilingual sites
- Multilingual = multiple languages; multi-regional = targets countries; can be both.
- Different URLs per language (not cookies/browser settings); hreflang annotations; Googlebot usually crawls from USA without Accept-Language header → dynamic language switching may hide variants.
- Language determined from visible content (not lang attribute or URL); one language per page; avoid side-by-side translations; translating only boilerplate creates poor duplicates.
- Don't auto-redirect by guessed language; provide links to other language versions. Localized words/IDNs fine; UTF-8; escape URLs.
- Geotargeting: locale-specific URLs and/or hreflang/sitemaps; show region/language selectors.
- URL structures: ccTLD example.de (clear, server location irrelevant; costly, single country), subdomain de.example.com (easy, separate servers; ambiguous), subdirectory example.com/de/ (easy, low maintenance; single server), URL parameters ?loc=de (NOT recommended).
- Signals: ccTLDs (vanity ccTLDs treated as generic), hreflang, server location (weak; CDNs), local addresses/phones, language & currency, local links, Business Profile. Google ignores geo meta tags (geo.position, distribution).
- Same-language duplicates across regions: pick preferred, rel=canonical + hreflang.
- gTLDs: .com .org .edu .gov etc.; regional .eu .asia; generic ccTLDs: .ad .ai .as .bz .cc .cd .co .dj .fm .io .la .me .ms .nu .sc .sr .su .tv .tk .ws.
