# Prevent user-generated spam / abuse

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Prevent user-generated spam / abuse
- Publish abuse policy; user reporting. Identify spam patterns (form completion time, IP ranges, UAs, usernames); user reputation system; noindex posts from new users until reputation earned; nofollow/ugc on untrusted links.
- Only index content meant for Search: shareable/generated/utility pages → noindex or robots-block by default.
- Manual moderation; blocklists (IP bans, Akismet, firewall deny); reCAPTCHA for sign-ups.
- Monitor: verify in SC (alerts), Page Indexing & Performance spikes, platform creation metrics & anomalies, spam signals (redirects, ads, keywords, encoded JS) via site: or Google Alerts, server logs, Safe Browsing API, language/geo sanity checks.
