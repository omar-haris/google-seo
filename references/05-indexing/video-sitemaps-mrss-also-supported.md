# Video sitemaps (ns http://www.google.com/schemas/sitemap-video/1.1); mRSS also supported

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Video sitemaps (ns http://www.google.com/schemas/sitemap-video/1.1); mRSS also supported
- Don't list videos unrelated to host page. All referenced URLs accessible to Googlebot (no robots block, no login/metafiles, no firewall; HTTP/FTP, not streaming protocols). Verify Googlebot to protect player/content URLs.
- Required: video:video, video:thumbnail_loc, video:title (escape/CDATA; match page), video:description (≤2048 chars; match page roughly), video:content_loc OR video:player_loc (content_loc preferred; not HTML/Flash; must differ from <loc>; player_loc used for YouTube/Vimeo iframes).
- Optional: duration (1–28800 s), expiration_date (omit if none; recurring → update), rating (0.0–5.0), view_count, publication_date, family_friendly (yes/no; default available with SafeSearch), restriction relationship=allow|deny ISO 3166, platform relationship=allow|deny (web, mobile, tv), requires_subscription yes/no, uploader (≤255 chars; info URL same domain), live yes/no, tag (≤32).
- DEPRECATED: video:category, video:gallery_loc, player_loc autoplay/allow_embed, video:price, video:tvshow.
- mRSS: media:content (medium=video, url, duration), media:player, media:title (≤100), media:description (≤2048), media:thumbnail, dcterms:valid, media:restriction (type=country), media:price (currency ISO 4217; rent/purchase/package/subscription; not for free).
