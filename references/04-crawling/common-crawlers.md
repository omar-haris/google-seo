# Common crawlers (always obey robots.txt; common-crawlers.json; *.googlebot.com / *.geo.googlebot.com)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Common crawlers (always obey robots.txt; common-crawlers.json; *.googlebot.com / *.geo.googlebot.com)
- Googlebot (Smartphone & Desktop UAs with Chrome/W.X.Y.Z evergreen version; token Googlebot) → Google Search incl. Discover, Images, Video mode, News.
- Googlebot-Image (tokens Googlebot-Image, Googlebot) → Images, Discover, Video mode, images/logos/favicons in Search.
- Googlebot-Video (Googlebot-Video, Googlebot) → video features.
- Googlebot-News (token only; crawls with Googlebot UAs) → Google News & app.
- Storebot-Google → all Google Shopping surfaces.
- Google-InspectionTool (tokens Google-InspectionTool, Googlebot) → Rich Results Test & URL Inspection only.
- GoogleOther, GoogleOther-Image, GoogleOther-Video → no product effect (R&D crawls).
- Google-CloudVertexBot (tokens Google-CloudVertexBot, Googlebot) → site-owner-requested Vertex AI Agents crawls.
- Google-Extended (token only, no own UA) → training & non-Search grounding control. Google intends to support shared machine-readable training preference "user-agent: __usage_ai-training" in early 2027.
- Use wildcards for Chrome version when filtering logs.
