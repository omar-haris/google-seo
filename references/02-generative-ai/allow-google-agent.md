# Allow Google-Agent (AI agents acting on user request)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Allow Google-Agent (AI agents acting on user request)
- UA contains "Google-Agent"; IPs in user-triggered-agents.json; optional signatures. Allow in CDN/WAF/bot detection; skip challenges for verified.
- Troubleshoot: allow-rule priority over ASN/data-center/AI-agent category blocks; skip CAPTCHAs & JS challenges (incl. in-page widgets); cover in-journey actions & APIs (search, filters, add-to-cart, booking, XHR/GraphQL/api.*); per-IP rate limits (shared egress pool); keep IP ranges synced; proxies preserve client IP, UA, signature headers.
