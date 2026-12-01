# Video SEO

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Video SEO
- Embed via <video>, <embed>, <iframe>, <object>; no fragment identifiers; JS-injected video must appear in rendered HTML; with Media Source API still inject container; don't require user action to load.
- Metadata: structured data (VideoObject), video sitemaps, OGP.
- Indexing reqs: watch page indexed AND performing well; video embedded on watch page; not hidden (paywall → paywall structured data); valid thumbnail at stable URL.
- File types: 3GP, 3G2, ASF, AVI, DivX, M2V, M3U, M3U8, M4V, MKV, MOV, MP4, MPEG, OGV, QVT, RAM, RM, VOB, WebM, WMV, XAP. No data URLs.
- Stable URLs for thumbnails & files (avoid expiring CDN URLs); can serve contentUrl only to verified Googlebot.
- Dedicated watch page per video (main purpose = watch one video). Not watch pages: blog review w/ embed, product 360 video, category list, movie review with trailer. Unique title/description per watch page.
- Third-party players (YouTube etc.): both may be indexed; still add structured data/sitemaps.
- URLs: watch page (sitemap <loc>), player (embedUrl / video:player_loc), file (contentUrl / video:content_loc).
- Thumbnail: poster attr / video:thumbnail_loc / thumbnailUrl / og:video:image; same URL across sources. Formats BMP, GIF, JPEG, PNG, WebP, SVG, AVIF; min 60x30 px; crawlable by Googlebot & Googlebot-Image; ≥80% pixels alpha >250.
- Structured data consistent with video; unique thumbnailUrl, name, description.
- Features: video previews (allow fetching files; max-video-preview), key moments (Clip markup with start/end/label — all languages; SeekToAction — limited languages; YouTube description timestamps). Opt out of key moments: nosnippet. LIVE badge: BroadcastEvent.
- Allow fetching file bytes (don't block M3U8 etc.); both page host & streaming host need capacity.
- Remove: 404 watch page, noindex, or expires / video:expiration_date (past date = no video results; don't set if no expiry).
- Region restriction: regionsAllowed / ineligibleRegion; sitemap <video:restriction relationship="allow|deny"> ISO 3166 codes, one per video.
- Monitor: Video indexing report, Video rich result report, Performance (Videos search appearance).
