# Gen AI controls

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Gen AI controls
- Uses of crawled content: AI model training (foundation models e.g. Gemini) and grounding (RAG; Search AI features + Gemini app).
- Controls: Search generative AI control (Search Console settings; grounding/display in AI Overviews, AI Mode, Discover AI; not training; not a ranking signal); Google-Extended (robots.txt; training & grounding for certain non-Search gen AI products; not ranking signal, doesn't affect Search inclusion); GoogleOther (robots.txt; R&D crawls, no Search effect); nosnippet / data-nosnippet / max-snippet (preview controls incl. AI Overviews/AI Mode; nosnippet & max-snippet prevent use as direct input); noindex (out entirely).
- Recipes: allow everything = accessible to Googlebot; opt out of Search AI but keep training = Search gen AI control exclude; stay in Search incl AI but limit training/other grounding = disallow Google-Extended; both = control + Google-Extended; limit passages = max-snippet/data-nosnippet/nosnippet; out of Search = noindex; paywalled content with AI snippet = paywall structured data + data-nosnippet or max-snippet.
