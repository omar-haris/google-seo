# Article (Article, NewsArticle, BlogPosting)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Article (Article, NewsArticle, BlogPosting)
- NO required properties; recommended: author (Person/Organization) with author.name, author.url (unique author page/social/bio; mark internal profile with ProfilePage), dateModified & datePublished (ISO 8601 with timezone), headline (concise), image (relevant, not logo; crawlable; ≥50K pixels; 16x9, 4x3, 1x1).
- Multi-part articles: rel=canonical to each page or view-all page (not page 1). Paywalled → subscription markup.
- Author best practices: include ALL visible authors; separate author objects for multiple authors (don't merge); use @type Person/Organization (not Thing) + url or sameAs; author.name only the name (no publisher, job title → jobTitle, honorifics → honorificPrefix/Suffix, no "posted by").
