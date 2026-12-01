# Pagination & incremental loading

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Pagination & incremental loading
- Patterns: pagination, load more, infinite scroll. Google doesn't click buttons or trigger user-action JS; crawls <a href>.
- Pagination best practices: sequential <a href> links to next page; optionally link back to first page; unique URL per page (?page=n); DON'T canonicalize to page 1 (each page self-canonical); no # fragments for page numbers; preload/prefetch for performance. Avoid indexing filter/sort variants (noindex or robots.txt patterns). Use sitemaps/MC feeds for full discovery.
