# Identify Google Search traffic (Referer)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Identify Google Search traffic (Referer)
- Google uses origin referrer policy (scheme+host only). Values: https://www.google.com/ or local google domains; Android app: android-app://com.google.android.googlequicksearchbox/https/www.google.com or google.com; Discover uses surface's values; Google Images same origins.
- Referer blank: private browsing, new tab in some browsers, native widget → browser, privacy extensions. JS tracking misses (consent, ad blockers).
- Check custom channel rules/referral exclusions; count only landing page requests (not resources).
- Mismatch with Search Console: privacy, client-side redirects replace referer / drop gclid, stricter Referrer-Policy, click vs session load, paid vs organic.
