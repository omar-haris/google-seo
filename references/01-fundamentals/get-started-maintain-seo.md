# Get started / maintain SEO (advanced)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Get started / maintain SEO (advanced)
- Understand crawl/index/serve; canonicals.
- Resources (images, CSS, JS) must not be robots-blocked & accessible anonymously; blocked resources visible only in URL Inspection.
- robots.txt to prevent crawling (duplicates, unimportant resources), not indexing. Sitemaps prioritize crawling (important for fast-changing content, media).
- International: multi-regional guidance, hreflang, locale-adaptive caveats.
- Moves: single URL → 301 (302 if temporary). Removed pages → custom 404 page with true 404 status (not soft 404). Site move → 301s + sitemaps + Change of Address.
- Crawling best practices: crawlable links; rel=nofollow for paid, login-required, untrusted/UGC links; crawl budget for very large sites (hundreds of millions of pages, or tens of millions changing frequently) → sitemaps with important/updated pages, robots.txt for unimportant; multi-page articles need crawlable next/prev links; infinite scroll → provide paginated version; block state-changing URLs (comments, account creation, add to cart) via robots.txt; reduce crawl rate only rarely; migrate HTTP → HTTPS.
- Key info in text not graphics; structured data (by hand, Markup Helper, Data Highlighter — breaks on layout changes).
- Content-specific: video & image best practices (block image indexing via robots.txt Disallow); child-directed tagging (COPPA); adult content labeling for SafeSearch; news: Publisher Center, News sitemap, flexible sampling, paywall markup, snippet controls, AMP/Web Stories; specialized features (recipes, events, jobs).
- UX is a ranking factor: HTTPS (HTTP marked "not secure"), speed (Core Web Vitals report, PageSpeed Insights), mobile-friendly (mobile crawler default; >60% mobile users).
- Search appearance: rich result features, favicon, article date, titles/snippets, snippet controls. Search Console reports.
