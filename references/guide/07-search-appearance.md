# Search appearance
### 7.1 Title links
- Every page needs a unique, descriptive, concise `<title>`. Avoid "Home", stuffing and boilerplate. There's no length limit, but titles are truncated to fit the device.
- Brand concisely, for example `Page – Brand`. Make the main title the most prominent text on the page (the first `<h1>`). Use the same language and script as the page. Don't put flight prices in titles.
- Google builds title links from: `<title>`, the main visible title, headings, `og:title`, large prominent text, other page text, anchor text, inbound link text and WebSite structured data.
- Google rewrites titles that are half-empty, outdated, inaccurate, micro-boilerplate, or have no clear main title or a language mismatch.

### 7.2 Snippets and meta descriptions
- Snippets come mostly from the page content and change with the query. Google uses the meta description when it describes the page better.
- Meta descriptions should be unique per page (put the site-level description on the home page and hubs). They can include structured facts such as author, date, price and maker. Generating them programmatically is fine if they're readable and varied. Don't write keyword lists or very short ones.
- **"Read more" deep links**: keep content visible (not hidden in tabs), don't force the scroll position with JS, and don't strip the #hash.
- **Featured snippets**: you can't mark a page as one. `nosnippet` opts out of both kinds of snippet. To drop only the featured snippet, lower `max-snippet`.

### 7.3 Site names, favicons, dates and sitelinks
- **Site name**:
  - Set it with `WebSite` structured data **on the home page** (domain or subdomain; not subdirectories; www and m count as the domain). Required: `name` and `url`. Optionally add `alternateName` entries in order of preference.
  - The name should be unique, concise, recognisable and not generic, and used consistently. Put the same markup on duplicate home pages (http/https, www/non-www).
  - Test with the Schema Markup Validator; the Rich Results Test doesn't support site names.
  - Fallbacks: add the lowercase domain as the last `alternateName`; as a last resort, use the lowercase domain as the `name`.
- **Favicon**: a `<link rel="icon">` (or shortcut icon or apple-touch-icon) **on the home page**. One per hostname. The home page must be crawlable by Googlebot and the icon by Googlebot-Image. It must be **square, ≥8×8 px (use >48×48)**, in BMP, GIF, ICO, PNG, JPEG, PPM or TIFF format, at a stable URL, and representative of the brand.
- **Byline dates**:
  - Show a visible, labelled date ("Published" or "Updated").
  - Add `datePublished` and `dateModified` in ISO 8601 with a timezone (Article, BlogPosting, NewsArticle or VideoObject).
  - Keep the visible and structured dates consistent. Never use future dates or the dates of events described on the page. Keep other dates on the page to a minimum.
- **Sitelinks**: automatic. Help them with informative headings and titles, a logical structure, and concise internal anchor text. Remove one by noindexing or removing the page.

### 7.4 Images
- Use `<img src>` (also inside `<picture>`, with an `img src` fallback). **CSS background images aren't indexed.** Use supported formats with matching file extensions, responsive `srcset`, and sharp, fast-loading images.
- Place images near relevant text. Use descriptive filenames (`black-kitten.jpg`, translated for localised versions). **Alt text is the most important image attribute**: make it descriptive and in context, without stuffing. Inline SVGs use `<title>`.
- Choose the preferred image with `primaryImageOfPage` or `image` on the main entity, or `og:image`. It should be relevant, not a logo, not text-heavy, not an extreme aspect ratio, and high resolution. Use the same URL for an image everywhere it appears.
- Opting out of inline display in Google Images: when the referrer is Google, return 200 or 204 with no content. This isn't cloaking.

### 7.5 Video
- Embed video with `<video>`, `<embed>`, `<iframe>` or `<object>`. The video must appear in the rendered HTML, must not need a user action to load, and must not load from a #fragment.
- Indexing requirements:
  - The **watch page is indexed and performing well**, and is a **dedicated watch page** (the video is the main purpose).
  - The video isn't hidden; use paywall markup if it's behind a paywall.
  - There's a valid thumbnail at a stable URL.
  - The file is in a supported format: 3GP, 3G2, ASF, AVI, DivX, M2V, M3U, M3U8, M4V, MKV, MOV, MP4, MPEG, OGV, QVT, RAM, RM, VOB, WebM, WMV or XAP. Data URLs aren't supported.
- Thumbnail: set it with `poster`, `thumbnailUrl`, `video:thumbnail_loc` or `og:video:image`, and use the same URL everywhere. It must be ≥60×30 px, crawlable, and ≥80% of its pixels must have alpha >250.
- Let Google fetch the video files (stable `contentUrl`; you may show it only to a verified Googlebot) to enable previews and **key moments**. Key moments come from Clip markup (all languages), SeekToAction (limited languages) or YouTube timestamps. To opt out of key moments, use `nosnippet`. For a **LIVE badge**, use BroadcastEvent plus the Indexing API.
- To remove a video: return 404, add noindex, or set `expires` or `video:expiration_date` (never set a past date by accident). Restrict by region with `regionsAllowed` or `ineligibleRegion`, or `video:restriction`.

### 7.6 Discover
- Any page that is indexed and follows Discover's policies is eligible; no tags are needed, and appearance isn't guaranteed.
- **Avoid clickbait and sensationalism.** Use titles that capture the essence of the story. Be timely and offer unique insight.
- Use **large images ≥1200 px wide, >300K pixels, 16:9**, enabled with `max-image-preview:large` (or AMP). Set them with `og:image` or schema, not a logo.
- Traffic from Discover is volatile and should be treated as supplemental. Track it in the Discover performance report (16 months).

### 7.7 Page experience, Core Web Vitals and interstitials
- There's no single page-experience signal. **Core Web Vitals are used in ranking**: **LCP ≤2.5 s, INP <200 ms, CLS <0.1**, measured on real users. Other aspects (HTTPS, mobile, ads, interstitials, clearly distinguishable main content) align with what the systems reward. Relevance still beats page experience. Chasing perfect scores just for SEO isn't worth it.
- **Interstitials**: use banners, not full-page overlays, and don't redirect users to a separate consent page. Required gates (age, consent) should overlay the content without redirecting. For adult age gates, verify Googlebot and serve it the content without the gate.

### 7.8 Other appearance features
- **Translated results**: Google may translate titles and snippets into about 21 languages. To opt out, use `notranslate`. Ad networks need to decode `*.translate.goog` URLs.
- **Web Stories**: must be valid AMP and self-canonical. The poster must be ≥640×853 at 3:4, the logo ≥96×96 at 1:1. Keep titles under 90 characters (under 70 is better), aim for about 280 characters per page (more than 180 characters on most pages makes a story ineligible for rich experiences), and keep videos under 15 s per page.
- **Preferred sources**: available to domains and subdomains. Add the button (`publisher.js` plus `<div google-add-preferred-source-btn>`) or a deeplink.
- **Search profiles**: add a badge linking to `profile.google.com/@handle`.
- **Top Places lists** must be curated, independent and not sponsored.
- **Visual elements** (vocabulary for audits):
  - Result types: text, rich, image and video results, plus exploration features (People also ask, Related searches).
  - Attribution elements: favicon, site name, visible URL and breadcrumb.
  - Text-result parts: title link, snippet, byline date, sitelinks, text-result image, rich attributes (such as star ratings).
- **Package tracking**: an Early Adopters API program, now **closed to new partners**.
- **UGC Fresh Data Program**: a dedicated ingestion pipeline for large forum, UGC and social platforms. To qualify:
  - Posts sit on stable, public, dedicated URLs (not feeds or profiles) and are attributable to public creator profiles.
  - Content is fresh within minutes, and engagement is updated within 72 h.
  - The platform uses OAuth 2.0 and validated JSON-LD, plus on-page `SocialMediaPosting` / `DiscussionForumPosting` markup with `interactionStatistic`.
  - It has moderation and reporting in place.
  - Apply with the form; replies take 6–8 weeks.
- **EEA aggregator, supplier and ecosystem units, Türkiye places sites, and South Africa badges**: register through interest forms.
- **AMP**: indexed like any other page. It must be valid, have equivalent content, use a sensible URL (`/amp/`), link to the canonical with `rel=amphtml` on the canonical and `rel=canonical` on the AMP page, and carry the same structured data. AMP on desktop gets no special features.
