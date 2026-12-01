# Create robots.txt

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Create robots.txt
- Hosted CMS may offer settings instead. File at root of host: https://www.example.com/robots.txt; exactly one per host; applies only to same protocol+host+port (not subdomains or http vs https); subdomains & non-standard ports can have own. Plain text UTF-8 (no word processors / curly quotes).
- Groups start with User-agent; one rule per line; processed top to bottom; crawler matches only the first most specific group; same-UA groups merged; default allowed; rules case-sensitive (paths); # comments.
- Rules: user-agent (required; * matches all except AdsBot crawlers which must be named explicitly), disallow, allow (paths start with /; directories end with /), sitemap (fully-qualified URL; zero or more; independent of groups). * wildcard supported in paths (and $ end). Unknown lines ignored.
- Upload via host; test in private window; Search Console robots.txt report; Google's open-source robots.txt parser library. Google finds it automatically; to refresh cache, submit updated robots.txt.
