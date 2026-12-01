# Build & submit sitemap

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Build & submit sitemap
- Formats: XML (most versatile; images, video, news, hreflang), RSS 2.0/mRSS/Atom 1.0 (recent URLs; video only), text (URLs only, .txt, nothing else). HTML sitemap pages can't be submitted. Google has no format preference.
- Limits: 50MB uncompressed or 50,000 URLs per sitemap; gzip ok; split + sitemap index. UTF-8. Place at root (sitemap affects only descendants of its directory unless submitted via SC). Absolute URLs. Include only canonical URLs you want in results; mobile/desktop separate URLs → list one (or annotate).
- XML: entity-escape values; Google IGNORES <priority> and <changefreq>; uses <lastmod> if consistently & verifiably accurate — reflects last SIGNIFICANT update (main content, structured data, links; not copyright date).
- Creation: CMS, manual (< few dozen URLs), generate from database. Order irrelevant.
- Submission is a hint: Search Console Sitemaps report, Search Console API, robots.txt "Sitemap: https://..." line (multiple allowed), WebSub for RSS/Atom.
- Cross-submission for multiple verified sites: one sitemap with multiple domains (via SC) or per-site sitemaps hosted centrally referenced from each site's robots.txt.
