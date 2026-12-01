# Localized versions (hreflang)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Localized versions (hreflang)
- Use when: only template translated (UGC forums), small regional variations in one language (en-US, en-GB, en-IE), fully translated content. Localized pages are duplicates only if main content untranslated.
- Three equivalent methods (pick one): HTML <link rel="alternate" hreflang="xx" href>, HTTP Link header (non-HTML like PDFs: Link: <https://...>; rel="alternate"; hreflang="en", ...), XML sitemap (<xhtml:link rel="alternate" hreflang> children under each <url>; xmlns:xhtml="http://www.w3.org/1999/xhtml"; children don't count toward URL limit).
- Google doesn't use hreflang or lang attribute to DETECT language (algorithmic).
- Rules: each version lists itself + all others; fully-qualified absolute URLs with protocol; cross-domain OK; generic language catchall (en) alongside regional; bidirectional (return links) required or ignored; partial sets OK but link new languages bidirectionally to dominant ones; x-default fallback for unmatched languages / selector pages (no language code needed).
- HTML: in well-formed <head>; identical set on each version; don't combine hreflang with other attributes like media in one link tag. Subdomain names (en, de) not used for targeting.
- Codes: ISO 639-1 language + optional ISO 3166-1 alpha-2 region (en-GB); region alone invalid; es-419 NOT supported; case-insensitive (uppercase region conventional); script via ISO 15924 (zh-Hant, zh-Hans, zh-Hans-US); "be" = Belarusian (not Belgium). Reserved codes EU, UN, UK have no effect (use GB).
- Common mistakes: missing return links, incorrect language codes, incorrect region codes. Tools: Aleyda Solis hreflang generator, Merkle hreflang tester.
