# Review snippet

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Review snippet
- Supported parent types: Book, Course list, Event, Local business & Organization (ONLY sites capturing reviews about OTHERS — no self-serving reviews), Movie, Product, Recipe, Software App; also CreativeWorkSeason, CreativeWorkSeries, Episode, Game, MediaObject, MusicPlaylist, MusicRecording.
- Ways: simple review, nested review, aggregate rating, nested aggregate rating. Individual review rating optional if author & date present.
- Technical: AggregateRating for many people's evaluation; refer to specific item (nest); reviews readily available on page; prefer ratings with comment + author; specific item not category/list; multiple reviews → also aggregate; DON'T aggregate reviews from other websites; NO fake or undisclosed incentivized reviews; local business/org: if entity controls reviews about itself (self-serving), pages with LocalBusiness/Organization review markup ineligible for star rich results; ratings sourced directly from users; no human-editor-compiled ratings for local businesses.
- Review required: author (valid name, <100 chars), itemReviewed (if not nested; valid types incl. Book, Course, CreativeWorkSeason/Series, Episode, Event, Game, HowTo, LocalBusiness, MediaObject, Movie, MusicPlaylist, MusicRecording, Organization, Product, Recipe, SoftwareApplication), itemReviewed.name, reviewRating (ratingValue; dot decimal). Recommended: datePublished, bestRating (default 5), worstRating (default 1).
- AggregateRating required: itemReviewed (if not nested) + name, ratingCount or reviewCount, ratingValue; recommended bestRating, worstRating.
