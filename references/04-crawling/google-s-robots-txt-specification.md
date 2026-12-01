# Google's robots.txt specification (RFC 9309)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Google's robots.txt specification (RFC 9309)
- REP not applicable to user-controlled fetchers (feeds) or safety crawlers (malware analysis).
- Location: top-level directory; supported protocols HTTP, HTTPS, FTP; URL case-sensitive; valid only for same host+protocol+port. Subdirectory robots.txt not checked. IDN = punycode equivalent. IP-host robots.txt only for that IP host. Standard ports (80/443/21) = default host.
- Status codes: 2xx processed; 3xx followed ≥5 hops then treated as 404 (no logical redirects via frames/JS/meta refresh); 4xx (except 429) = no robots.txt → no restrictions (don't use 401/403 to limit crawl rate); 5xx & network/DNS errors: first 12 hours stop crawling while retrying; then up to 30 days use last good cached copy (503 retried frequently); no cache → no restrictions; after 30 days: if site generally available behave as no robots.txt, else stop crawling while periodically checking.
- Caching up to 24 hours (longer if refresh fails); shared across crawlers; Cache-Control max-age can adjust.
- Format: UTF-8 plain text; CR, CR/LF, or LF; BOM & invalid lines ignored; non-UTF-8 chars may break rules. SIZE LIMIT 500 KiB (content beyond ignored).
- Syntax: field:value #comment; field names case-insensitive; values (paths) case-sensitive. Supported fields ONLY user-agent, allow, disallow, sitemap — crawl-delay NOT supported. Rules without path ignored. Path relative to root, must start with /.
- disallow: blocked content can't be indexed but URL may be indexed without snippet.
- sitemap: absolute URL, may be other host, unlimited, not tied to user-agent groups.
- Grouping: repeated user-agent lines share group; most specific matching user agent group used (version suffixes/wildcards in UA ignored: googlebot/1.2 = googlebot); group order irrelevant; multiple groups for same UA merged; specific and * groups NOT combined. Non-rule lines (sitemap) don't break groups.
- Matching: path compared to percent-encoded URL path (raw UTF-8 canonicalized). Wildcards: * (0+ chars), $ (end of URL). Trailing * ignored. Examples: /fish matches /fish.html, /fishheads, /fish.php?id= but not /Fish.asp or /catfish; /fish/ only folder; /*.php contains .php; /*.php$ ends with .php; /fish*.php.
- Precedence: most specific (longest path) rule wins; on conflict (equal) least restrictive (allow) wins. e.g., allow:/page vs disallow:/*.htm on /page.htm → disallow (longer); allow:/$ disallow:/ → only root allowed.
