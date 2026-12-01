# Subscription & paywalled content

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Subscription & paywalled content
- Differentiates paywalls from cloaking. JSON-LD or microdata. Don't nest content sections; only .class selectors in cssSelector. Don't supply content to browser at serve time if access must be restricted.
- Steps: wrap paywalled sections with class (e.g., .paywall); add NewsArticle (or CreativeWork types: Article, NewsArticle, Blog, Comment, Course, HowTo, Message, Review, WebPage; multiple types allowed) with isAccessibleForFree: false and hasPart WebPageElement {isAccessibleForFree: false, cssSelector: ".paywall"}; multiple sections → array.
- AMP: amp-subscriptions; authorization endpoint grants Google bots; same bot policy AMP/non-AMP (content mismatch errors).
- Gen AI: AI Overviews/AI Mode use same preview controls; allow Googlebot & Googlebot-News to crawl paywalled sections; data-nosnippet / max-snippet to limit display.
