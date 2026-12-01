# Pause an online business

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Pause an online business
- Recommended: keep site online & limit functionality — disable cart; banner/popup with status (use data-nosnippet; follow interstitial guidance); update structured data (availability, events cancelled, LocalBusiness hours); Merchant Center availability; recrawl home via SC, many pages via sitemaps.
- Not recommended: disabling whole site (lose knowledge panel info, SC verification fails, re-indexing slow/uncertain).
  - 1–2 days: 503 informational page; longer: indexable placeholder home page with 200; quick hide: temporary removal.
- Disabling best practices: keep robots.txt crawlable (NEVER 503 robots.txt — blocks all crawling); confirm 503 with curl; Retry-After header; static HTML, inline CSS, base64 images; clear user guidance. DON'T disallow all in robots.txt; DON'T use 403/404/410/noindex (removes URLs); DON'T use removal tool for closures.
- FAQs: even a few weeks' closure hurts; excluding non-essential products ok via limiting functionality; reducing crawl rate possible but hurts freshness (remember to reset); Google crawls from US — don't block US/regions; don't use Removals tool for out-of-stock (mark out of stock instead).
