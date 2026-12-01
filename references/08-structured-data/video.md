# Video (VideoObject)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Video (VideoObject)
- Features: video results, LIVE badge (BroadcastEvent; use Indexing API when live, when ended with endDate, on changes), key moments (Clip; SeekToAction; YouTube description timestamps). Opt out of key moments: nosnippet.
- YouTube timestamps: [hour]:[minute]:[second], label on same line, one per line, linked, ≥1 word label, chronological.
- Clip/SeekToAction: video deep-linkable to non-start points; VideoObject on page where users can watch; duration ≥30 s; required VideoObject props; no two clips share start time; SeekToAction requires fetchable video files.
- Required: name (unique), thumbnailUrl (unique; thumbnail guidelines), uploadDate (ISO 8601 with timezone).
- Recommended: contentUrl (most effective; actual file bytes, not page), creator/author (name, url), description (unique; HTML ignored), duration (ISO 8601 PT00H30M5S), embedUrl (player URL), expires (omit if not expiring), hasPart (Clip), ineligibleRegion (Place ISO 3166-1), interactionStatistic (WatchAction, LikeAction, CommentAction, ShareAction; userInteractionCount), publication (BroadcastEvent), regionsAllowed.
- BroadcastEvent: isLiveBroadcast true, startDate, endDate (required once finished; future = scheduled). No vulgar language.
- Clip: name, startOffset (seconds), url (same URL path + time param), endOffset.
- SeekToAction: potentialAction with startOffset-input "required name=seek_to_second_number" and target URL with {seek_to_second_number} placeholder.
