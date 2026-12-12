# AI features (AI Overviews, AI Mode)

> **Retired 2 Dec 2026.** Google removed the "AI features and your website" page; it now redirects to the AI optimization guide (`../sources/google-search/search/docs/fundamentals/ai-optimization-guide.md`), which took over its content and added a section on controlling how content appears in generative AI features. Use that page as the source.

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## AI features (AI Overviews, AI Mode)
- AI Overviews show only when additive (often don't trigger); AI Mode for exploration/reasoning/comparisons. Both may use query fan-out; different models → different links.
- Eligibility: indexed + snippet-eligible; NO additional technical requirements; no special optimization required.
- Best practices: allow crawling in robots.txt AND CDN/hosting (bot protection); internal links; page experience; important content in text; supporting images/video; structured data matches visible text; Merchant Center & Business Profile up to date.
- Measurement: included in Search Console Performance "Web" search type. Clicks from AI Overview pages tend to be higher quality (more time on site).
- Control: robots.txt for Googlebot; nosnippet, data-nosnippet, max-snippet, noindex; Google-Extended for other systems. Preview control troubleshooting: verify in URL Inspection; wait for recrawl (days to months).
