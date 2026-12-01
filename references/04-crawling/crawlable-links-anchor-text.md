# Crawlable links & anchor text

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Crawlable links & anchor text
- Only <a href> reliably crawled; href must resolve to real URL (no javascript: / script events).
- Anchor text inside <a>; title attribute fallback if empty; image links use alt as anchor text. JS-inserted anchor text must be in rendered HTML.
- Good anchor text: descriptive, concise, relevant; not generic ("click here"), not overly long, no keyword cramming. Context words around links matter; don't chain adjacent links.
- Internal links: every important page linked from at least one other page; contextual cross-linking.
- External links build trust (cite sources); nofollow only for untrusted; paid → sponsored/nofollow; UGC → ugc/nofollow.
