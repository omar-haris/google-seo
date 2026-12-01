# Redirects (301-redirects)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Redirects (301-redirects)
- Permanent (target shown; canonical signal): 301, 308, instant meta refresh (0s), instant HTTP refresh, JS location (only if no server/meta option), crypto redirect (link + explanation; last resort).
- Temporary (source shown; no canonical signal): 302, 303, 307, delayed meta refresh (>0s).
- Server-side most reliably interpreted; Apache mod_alias/mod_rewrite [R=301], NGINX return 301. PHP header() before output.
- Use permanent when sure it won't revert; temporary for temporarily unavailable services.
- Old URLs may show as "alternate names" after a move; normal, fades.
