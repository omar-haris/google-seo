# Website testing (A/B, multivariate)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Website testing (A/B, multivariate)
- Small changes rarely affect snippet/ranking.
- Don't cloak (no different URLs/content for Googlebot; via server logic or robots.txt). Googlebot generally doesn't support cookies → sees cookieless version.
- Multi-URL tests: rel=canonical on variants to original (preferred over noindex).
- Redirect tests: 302 (not 301); JS redirects fine.
- Run only as long as needed; then remove test URLs/scripts. Unnecessarily long experiments (esp. one variant to large % of users) may be treated as deception.
