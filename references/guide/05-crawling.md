# Crawling (developers.google.com/crawling/docs)
### 5.1 Google's crawlers
- **Common crawlers** always obey robots.txt. Their reverse DNS is `*.googlebot.com` or `*.geo.googlebot.com`.

  | Token | Affects |
  |---|---|
  | `Googlebot` (Smartphone + Desktop; you can't target one separately) | Search, Discover, Images, Video, News |
  | `Googlebot-Image` | Images, Discover, logos and favicons |
  | `Googlebot-Video` | Video features |
  | `Googlebot-News` (token only) | Google News |
  | `Storebot-Google` | Shopping |
  | `Google-InspectionTool` | Testing tools only |
  | `GoogleOther` (also `-Image`, `-Video`) | Research and development; no product effect |
  | `Google-CloudVertexBot` | Vertex AI agents built by site owners |
  | `Google-Extended` (token only) | Gemini training and non-Search grounding |

- **Special-case crawlers** may ignore robots.txt. Their reverse DNS is `rate-limited-proxy-*.google.com`.
  - `AdsBot-Google`, `AdsBot-Google-Mobile` and `Mediapartners-Google` **ignore the `*` group, so you must name them**.
  - These ignore robots.txt entirely: Google-Safety, GoogleDocs, Pageburst, PlayStore-Google, Google-Calendar-Importer, Google-Edu and Google-analytics-postbacks.
- **User-triggered fetchers** ignore robots.txt:
  - Google-Agent (AI agents acting for a user; allow it in your CDN or WAF; it is testing Web Bot Auth signing as `agent.bot.goog`).
  - FeedFetcher-Google, Google-Site-Verification, Google-Read-Aloud (opt out with `<meta name="google" content="nopagereadaloud">`), Google-GeminiNotebook, GoogleMessages, PageSpeed Insights (Chrome-Lighthouse), APIs-Google, Google Web Preview, Google-Pinpoint and GoogleProducer.
- **Verify Googlebot** with a reverse DNS lookup on the IP. The result must end in googlebot.com, google.com or googleusercontent.com, and a forward lookup must return the same IP. Alternatively, match the IP against the published JSON ranges. The user-agent string is often spoofed.
- **Limits**:
  - Googlebot for Search fetches the **first 2 MB** of HTML and other supported files, uncompressed and **including the HTTP response headers**, and the **first 64 MB of a PDF**. Bytes after the cutoff aren't rendered or indexed, so put meta tags, title, canonical and key structured data early, and avoid inline base64 images and huge inline CSS/JS. Each CSS or JS resource has its own 2 MB limit. Google's default for other crawlers is 15 MB.
  - It supports HTTP/1.1 and HTTP/2. HTTP/2 gives no ranking boost; respond with 421 to opt out.
  - It supports gzip, deflate and br compression.
  - It supports ETag/If-None-Match (preferred) and Last-Modified/If-Modified-Since. You can return 304 to any Googlebot request when nothing has changed.
  - Check what actually reaches the crawler, not only what the origin sends: `curl -sI <url>` for an `ETag`/`Last-Modified`, then repeat with `-H 'If-None-Match: <etag>'` and expect 304. Pages rendered per request (cookies or session read in a shared layout) send `no-store` and no validator at all. A CDN feature that rewrites HTML on the way out can also drop the origin's ETag (our audit, Dec 2026: Cloudflare "Automatic HTTPS Rewrites" and "Replace insecure JavaScript libraries"). That is CDN behaviour, not a Google statement; turn such rewrites off when the origin already serves clean HTTPS HTML.
  - It crawls mostly from US IPs with no Accept-Language header, and uses Pacific Time.
  - It averages at most about one request every few seconds per site.
- Googlebot **declines permission prompts** (camera, location and so on). It doesn't keep cookies, localStorage or sessionStorage between page loads. It needs HTTP for content, not WebSockets or WebRTC. It doesn't click, scroll or type.

### 5.2 robots.txt (Google's interpretation of RFC 9309)
- One file at the host root (`https://host/robots.txt`). It applies only to that **protocol + host + port**, so subdomains and http vs https need their own files. Files in subdirectories are ignored.
- The file must be UTF-8 plain text, up to **500 KiB**; anything after that is ignored.
- Supported fields: `user-agent`, `allow`, `disallow`, `sitemap`. Field names are case-insensitive; **paths are case-sensitive**. Paths start with `/`. A rule with no path is ignored.
- Wildcards: `*` matches any characters and `$` marks the end of the URL. A trailing `*` is ignored.
- Groups: Google uses **one group, the most specific matching user-agent**; the order of groups doesn't matter. Groups for the same user-agent are merged. A specific group and the `*` group are **not** combined.
- **Rule precedence**: the longest (most specific) path wins. When rules tie, **the least restrictive (allow) wins**.
- `sitemap:` lines take absolute URLs, can point to other hosts, can repeat, and aren't tied to any group.
- How the response status affects robots.txt:
  - **2xx**: the file is used.
  - **3xx**: at least 5 hops are followed, then it's treated as 404.
  - **4xx (except 429)**: treated as no robots.txt, so there are no restrictions.
  - **5xx, 429 or network errors**: crawling stops for 12 hours. For up to 30 days Google uses the last cached copy. After that, it acts as if there's no file if the site is otherwise available; if the site is unavailable, crawling stops.
- Google caches robots.txt for **up to 24 hours**. Use "Request a recrawl" in the robots.txt report to refresh it faster.
- **robots.txt controls crawling, not indexing.** A disallowed URL can still be indexed without a snippet if other pages link to it. Noindex and other meta rules on blocked pages are never seen. To keep a page out of the index, allow crawling and use `noindex`, or password-protect it.
- Useful rules:
  - Block everything: `User-agent: *` + `Disallow: /`.
  - Allow everything: an empty `Disallow:`.
  - Block one crawler, or allow only `/public/`.
  - Hide everything from Search but keep Shopping: `*` disallowed, then `Storebot-Google` allowed.
  - Block all images: `User-agent: Googlebot-Image` + `Disallow: /`.
  - Block a file type: `Disallow: /*.gif$`.
- Don't use robots.txt for private content; the file is public and the URLs can still be indexed. Don't toggle robots.txt to shift crawl budget around.

### 5.3 HTTP status codes and network errors
- **200**: content goes on to indexing, which still isn't guaranteed. Error-like content counts as a **soft 404**. **204**: nothing to index.
- **301 and 308**: a strong signal that the target is canonical. **302, 303 and 307**: a weak signal. Redirects are followed for up to **10 hops**; Google recommends ≤3 and fewer than 5. **304**: the content hasn't changed.
- **4xx (except 429)**: the URL is dropped from the index and gets crawled less often. They don't reduce crawl rate, so **don't use 401 or 403 to throttle crawling**. 404 and 410 are treated the same for indexing; 410 gets rechecked less often.
- **429, 5xx, timeouts, resets and DNS errors**: crawling slows down. Already indexed URLs are kept for a while and then dropped; network-unreachable URLs can be dropped within **days**.
- **Emergency crawl reduction**: return 503, 429 or 500 for a short time (hours to 1–2 days), optionally with `Retry-After`. Returning them for more than about 2 days gets URLs dropped. **Never return 503 for robots.txt.** You can file a request to lower the crawl rate; you can't request a higher one.
- **DNS**: the firewall must allow Google over UDP and TCP; A and CNAME records must be correct; every name server must answer the same; propagation can take 72 hours.

### 5.4 Crawl budget (only for very large sites)
- This matters if you have 1M+ pages changing weekly, 10K+ pages changing daily, or many URLs listed as "Discovered – currently not indexed". Otherwise, a current sitemap and regular Page Indexing checks are enough.
- Each hostname has its own budget. Budget = crawl capacity (hostload: it rises with fast, stable responses and falls with latency, 5xx and 429) plus crawl demand (perceived URL inventory, popularity and staleness).
- How to improve it:
  - Consolidate duplicates.
  - Block unimportant URLs with robots.txt. Don't use noindex for this, because noindexed pages still get fetched.
  - Return 404 or 410 for removed pages. Fix soft 404s.
  - Keep sitemaps current with `lastmod`. Avoid redirect chains.
  - Make pages fast. Support 304.
- To get more budget, add server capacity (if you see "Hostload exceeded") or improve the content's value and uniqueness.
- **Faceted navigation**: if facet URLs don't need indexing, block their parameters in robots.txt (for example `disallow: /*?*color=`) or move filters into `#fragments`. Canonical and nofollow are weaker options. If facets must be indexable, use `&` as the separator, keep filters in a consistent order with no duplicates, and **return 404 for combinations with no results**.
