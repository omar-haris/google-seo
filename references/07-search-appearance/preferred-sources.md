# Preferred sources

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Preferred sources
- Users select preferred sources → more likely in Top Stories with "preferred" badge; also AI Mode & AI Overviews badges (site must be included in Search gen AI features in SC). Global for Top Stories.
- Only domain/subdomain-level sites (not subdirectories). Check in source preferences tool.
- Implementations: standard JS button (recommended): <script async src="https://news.google.com/swg/js/v1/publisher.js"></script> + <div google-add-preferred-source-btn></div>; data-theme light|dark; data-lang override. Advanced: ESM import or IIFE with preferred-sources-control="manual" + PREFERRED_SOURCE callback queue. Deeplink to source preferences tool (text/image links, social, newsletters). Official button assets.
