# Indexing controls
### 6.1 Robots meta tag, X-Robots-Tag and data-nosnippet
- Set them with `<meta name="robots|googlebot|googlebot-news" content="...">` or the `X-Robots-Tag:` HTTP header. The header works for PDFs, images and other non-HTML files, and can name a user-agent (`googlebot: noindex`). They're only read if the page can be crawled. When rules conflict, **the more restrictive one wins**.
- The rules:
  - `all` is the default. `noindex` keeps the page out of results. `nofollow` stops links being followed. `none` = noindex + nofollow.
  - `nosnippet`: no text snippet or video preview anywhere, including AI Overviews and AI Mode, and the page can't be used as direct input to them.
  - `indexifembedded`: used together with noindex, it lets the content be indexed when embedded in an iframe.
  - `max-snippet:[n]`: 0 = nosnippet, -1 = no limit. It also limits AI input.
  - `max-image-preview:none|standard|large`. Discover needs `large`.
  - `max-video-preview:[s]`: 0 = a static image only, -1 = no limit.
  - `notranslate`, `noimageindex`, and `unavailable_after:[date]` (RFC 822/850 or ISO 8601 dates).
- `data-nosnippet` goes on `span`, `div` or `section` elements. Add it when the element is created; don't toggle it later with JavaScript. Structured data inside it is still used.
- Robots preview limits don't apply to structured data, except `description` fields, which follow `max-snippet`.
- `<meta name="robots" content="noindex">` works even in the `<body>`. Putting noindex in robots.txt is **not supported**.
- After adding noindex, the page drops out when Google next crawls it, which can take months for unimportant pages. Request a recrawl to speed it up, or use the Removals tool if it's urgent.

### 6.2 Other meta tags Google supports
`description`; `google-site-verification` (case-sensitive); charset and Content-Type (UTF-8; quote the http-equiv value); `viewport` (signals mobile-friendly); `rating` with `adult` or the RTA label (SafeSearch); `googlebot` `notranslate`; `google` `nopagereadaloud`. Prefer a server-side 301 over meta refresh. Avoid injecting or changing meta tags with JavaScript.
- **A valid `<head>` matters.** Only `title, meta, link, script, style, base, noscript, template` belong there. An invalid element such as `iframe` or `img` ends the head for Google, and **everything after it is ignored**.

### 6.3 Canonicalization and duplicates
- Duplicates come from region, device, protocol, sort/filter parameters, and accidental copies such as staging sites. They aren't spam. Google clusters pages by their main content and picks the most complete, useful one. **Your preference is a hint, not a rule.**
- Signals, strongest first: **redirects** and **`rel=canonical`** (both strong), then **inclusion in a sitemap** (weak), plus Google's own preference for HTTPS and for URLs inside hreflang clusters. Combining them makes them stronger.
- Rules:
  - Use absolute URLs in canonicals. The `<link>` must be in the `<head>`, or use the HTTP `Link` header for PDFs. Use one method, not both.
  - Add a **self-referencing canonical**.
  - Don't send conflicting signals (for example, the sitemap says URL A and the canonical says URL B). Don't use #fragments as canonicals.
  - **Don't use robots.txt, the URL removal tool or noindex to choose a canonical.**
  - Link internally to the canonical URL.
  - With hreflang, the canonical must be in the same language.
  - With JavaScript: put the canonical in the HTML and never change it to a different value with JS. If you can't put it in the HTML, set it only with JS.
  - A `rel=canonical` that also carries hreflang, lang, media or type attributes is ignored for canonicalization.
- HTTPS is preferred unless the certificate is bad, the page has insecure dependencies, it redirects to HTTP, or it has a canonical pointing to HTTP. Reinforce HTTPS with redirects, canonicals and HSTS. Don't list HTTP URLs in sitemaps or hreflang.
- Troubleshooting:
  - URL Inspection shows the canonical Google chose.
  - Make clustered pages clearly different; re-evaluation can take about 2 weeks.
  - Common causes: missing hreflang, a CMS outputting the wrong canonical, server misconfiguration, a hack (an injected cross-domain canonical), syndication (ask partners to noindex; canonical isn't recommended for this), copycat sites (file a DMCA request).
- Pages translated into another language aren't duplicates unless only the boilerplate is translated.

### 6.4 Redirects
- **Permanent** (the target is shown in results): 301 and 308 (best), instant meta refresh (0 seconds), JS `location` (only if nothing else is possible), and a "crypto redirect" (a link with an explanation, as a last resort). **Temporary** (the source stays in results): 302, 303, 307, and a delayed meta refresh.
- 301s don't lose PageRank. Old URLs may show for a while as "alternate names"; this is normal.
- Don't redirect many removed URLs to the home page. Google treats that as a soft 404. Redirect only to a real equivalent page.

### 6.5 JavaScript SEO
- The pipeline is crawl → render queue → render (evergreen Chromium) → index. Server-side rendering or pre-rendering is still recommended. **Dynamic rendering is a workaround, not a recommended solution.** It isn't cloaking if the content is similar.
- Rules:
  - Links must be `<a href>` with real URLs. Use the **History API, not #fragments**, for routing; the AJAX crawling scheme has been dead since 2015. Every view needs its own URL.
  - Use meaningful status codes. Avoid **soft 404s in SPAs**: redirect with JS to a URL that returns a real 404, or inject noindex.
  - noindex in the original HTML can stop rendering, so JS can't remove it later.
  - Use content-fingerprinted filenames (`main.2bb85551.js`), because the renderer may ignore cache headers.
  - Use feature detection and polyfills (Googlebot has no WebGL, for example).
  - Web components: content must appear in the rendered HTML (use `<slot>`).
  - JSON-LD injected by JS works; test it.
  - JS paywalls must not ship the full text to the browser before checking access.
- **Lazy-loading**: load content when it enters the viewport (native `loading=lazy` or IntersectionObserver), never on scroll, click or tap. Don't lazy-load above-the-fold content.
- **Infinite scroll**: give each chunk a persistent unique URL with stable content (`?page=12`, not `?date=yesterday`), link the chunks in sequence, and update the URL with `pushState`.
- Test with URL Inspection or the Rich Results Test: check the rendered HTML, console messages and blocked resources. CSS `content:` text and canvas or plugin content (Flash, Java, Silverlight) aren't indexed.

### 6.6 Mobile-first indexing
- Google indexes and ranks the **mobile version**. Responsive design is recommended. Dynamic serving needs `Vary: User-Agent`. Separate URLs (m-dot) need `rel=alternate` on desktop and `rel=canonical` on mobile pointing to desktop.
- The mobile version must have the **same content, headings, title, meta description, structured data (with mobile URLs), robots meta, alt text, images and videos** as desktop. Accordions and tabs are fine. Mobile must not be noindexed or nofollowed, and its resources must not be blocked.
- For m-dot sites: the same error status on both, no fragments, no many-to-one redirects (such as everything to the mobile home page), the same links (or put them in a sitemap), hreflang pointing mobile to mobile and desktop to desktop, and enough server capacity.
- Ads must meet the Better Ads Standard. Videos should be easy to find without much scrolling.

### 6.7 URL structure
- URLs must follow IETF STD 66 and percent-encode non-ASCII characters in hrefs. Don't use fragments to change content. Use `key=value&key2=a,b` parameters, and don't repeat a key.
- Use descriptive words in the audience's language, **hyphens not underscores**, and as few parameters as possible. URLs are **case-sensitive**, so normalise case. Keep session IDs out (use cookies).
- Watch for URL explosions from additive filters, sort or referral parameters, infinite calendars (nofollow future dates) and broken relative links (use root-relative links). Block these with robots.txt.

### 6.8 Links
- Only `<a href>` links are reliably crawled. Anchor text should be descriptive, concise and natural, not "click here" and not stuffed. The text around the link matters; don't stack links next to each other. For image links, the alt text acts as the anchor text; the title attribute is a fallback.
- Every important page needs at least one internal link. Linking out to sources builds trust.
- Qualify links with `rel="sponsored"` (paid; nofollow also accepted), `rel="ugc"` (user content; you can lift it for trusted users) or `rel="nofollow"` (untrusted). To stop crawling of URLs on your own site, use robots.txt, not nofollow.
- Google judges importance from internal links (click depth and number of links), not from URL structure. Link to your best sellers from the home page.

### 6.9 Sitemaps
- You need one if your site is large, new with few links, or has a lot of media or news. You may not need one if it's small (≤ about 500 important pages) and well linked internally.
- Formats: XML (versatile), RSS 2.0, mRSS or Atom 1.0 (recent URLs only), or text (URLs only). An HTML sitemap page can't be submitted.
- Limits: **50,000 URLs or 50 MB uncompressed** per file. gzip is allowed. Sitemap index files can't be nested, can hold ≤50k `loc` entries, and you can submit ≤500 of them per site. Use UTF-8, absolute URLs, and **canonical URLs only**. Put the file at the root, because a sitemap only covers its own directory unless submitted in Search Console. List only one of the mobile or desktop URLs (or annotate both).
- `lastmod` is used only if it is consistently and verifiably accurate, and it should mark **significant** changes (content, structured data, links), not a copyright-year bump. `priority` and `changefreq` are **ignored**.
- Submit through the Search Console Sitemaps report, the Search Console API, a robots.txt `Sitemap:` line, or WebSub for feeds. Submitting is only a hint. Don't resubmit an unchanged sitemap many times a day. Cross-site submission works for verified properties.
- **Image sitemaps**: `<image:image>` (≤1,000 per URL) and `<image:loc>`. Images can be on a CDN as long as you verify it. The caption, title, geo_location and license tags are deprecated.
- **News sitemaps**: articles from the **last 2 days** only, ≤1,000 entries. Required: `news:publication` (`name` exactly as shown on Google News, `language` as ISO 639 with zh-cn or zh-tw for Chinese), `publication_date` (the original publish time) and `title`. Update the same file; don't create a new one.
- **Video sitemaps**: required are `thumbnail_loc`, `title`, `description` (≤2048 characters), and `content_loc` or `player_loc` (content_loc is preferred and must differ from the page URL). Optional: `duration` (1–28,800 s), `expiration_date`, `rating` (0–5), `view_count`, `publication_date`, `family_friendly`, `restriction` (allow or deny, ISO 3166), `platform` (web, mobile, tv), `requires_subscription`, `uploader`, `live` and `tag` (≤32). Don't list videos unrelated to the page.
- **hreflang in sitemaps**: use the `xhtml` namespace and `<xhtml:link rel="alternate" hreflang>` for every variant, including the page itself.

### 6.10 Removing content
- The **Removals tool** works within about a day and lasts about 6 months. Make it permanent by removing the content (most secure), password-protecting it, or adding noindex. Cover every URL variant.
- **Images**: block them in robots.txt (`Googlebot-Image`) or send an X-Robots-Tag noindex on the image response. Don't use both.
- **Redaction**: black boxes, tiny fonts and matching colours aren't real redaction, because OCR, edit history and metadata survive. Flatten images, remove metadata and use proper redaction tools. If something leaks: remove it, use the Removals tool, and republish the corrected file at a **new URL**.
- Indexable file types: HTML, PDF, PS, DOC/DOCX, XLS/XLSX, PPT/PPTX, ODT/ODS/ODP, RTF, EPUB, HWP, TXT/source code, CSV, XML, SVG, KML/KMZ, GPX, TeX and WML. Image formats: BMP, GIF, JPEG, PNG, WebP, SVG and AVIF.
