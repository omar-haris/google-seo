# Site names

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Site names
- Per site (domain or subdomain; www. and m. equivalent to domain); NOT subdirectories. All languages, mobile & desktop.
- Sources: WebSite structured data on HOME PAGE (most important), og:site_name, <title>, headings, home page text.
- Choose: unique, accurate, not misleading; concise commonly-recognized (no "Inc"); not generic ("Best Dentists In Iowa"); consistent across home page; alternateName(s) in preference order.
- Technical: one name per site; markup on root home page (subdomain falls back to domain name); home page crawlable; duplicate home pages (http/https, www/non-www) carry same markup; nest in existing WebSite node.
- Required: name, url (canonical home page). Recommended: alternateName (array).
- Test with Schema Markup Validator (Rich Results Test doesn't support site names), URL Inspection, recrawl (days–weeks).
- Not selected? verify consistency, no errors, not a subdirectory, redirects work; add alternateName; add lowercase domain (example.com) as last alternate; last resort set name to lowercase domain.
