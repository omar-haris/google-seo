# URL structure (requirements)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## URL structure (requirements)
- IETF STD 66; percent-encode reserved chars. No fragments for content (use History API). Parameters: key=value&key2=v1,v2 (not [k:v] or ,, syntax).
- Best practices: descriptive words not IDs; audience's language (transliterated ok); percent-encode non-ASCII in hrefs; HYPHENS not underscores (no joined words); few parameters; URLs case-sensitive (normalize case if server treats same); multi-regional: ccTLD (example.de) or gTLD subdirectory (/de/).
- Issues creating URL explosions: additive filtering, irrelevant params (referral, sort, session IDs → use cookies), infinite calendars (nofollow future pages), broken parent-relative links (use root-relative). Fix via robots.txt blocking dynamic/infinite URLs; faceted navigation guide.
