# Site move WITH URL changes (HTTP→HTTPS, domain change, path changes)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Site move WITH URL changes (HTTP→HTTPS, domain change, path changes)
- Best practices: move in sections for large sites (test with a stable section first); change ONE thing at a time (domain, then CMS/layout); time during low traffic; expect fluctuation (medium sites few weeks+, large longer); 301/permanent redirects DON'T lose PageRank; use SC per property; every old & new URL must be crawled; per-URL process.
- Prepare: same CMS preferably; transfer images/PDFs; TLS certs for HTTPS; correct robots.txt for new site (plan removing dev blocks/noindex); 404/410 for deleted content; verify ALL variants (www/non-www, http/https) of old & new; keep verification; carry over settings (crawl rate "Let Googlebot determine", re-upload disavow file); check purchased domain for manual actions & leftover URL removals; analytics on both; server capacity (Google crawls new site more heavily; warn host).
- URL mapping: wildcard redirect for simple domain change; else list old URLs (sitemaps, logs/analytics top traffic, SC Links report, CMS, recent logs; include images, videos, JS, CSS); map to new.
- Update new site: self-referencing canonicals, hreflang to new URLs, internal links; save new sitemap & list of linking sites.
- Redirects: server-side permanent (301/308); client-side last resort. Small/medium sites move all at once; large sites by section. Avoid chains: Googlebot follows up to 10 hops, ideally ≤3 and <5 — redirect directly to final.
- Start: enable redirects; DON'T redirect many old URLs to irrelevant single URL like home page (soft 404) — consolidated content OK; fix canonicals & noindex; test redirects (URL Inspection, scripts); Change of Address tool for domain/subdomain changes only (not HTTP→HTTPS, www/non-www, path moves) — submit for all verified variants of old domain; keep redirects ≥1 YEAR (indefinitely for users); submit new sitemap (old can be removed).
- Update links: internal, external (prioritize by visits), social profiles, ad campaigns.
- Monitor: both sitemaps (old indexed count drops to 0; redirect warnings normal), Index Coverage, Performance queries, server logs, GA real-time. Resources: Aleyda Solis checklists, Screaming Frog guide, SEO office hours.
- Common mistakes: leftover noindex/robots.txt blocks (missing robots.txt should return 404); incorrect redirects to non-existent URLs; other crawl errors; insufficient server capacity; not updating sitemaps.
