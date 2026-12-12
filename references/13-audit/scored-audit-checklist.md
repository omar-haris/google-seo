# SEO audit checklist (scored table)
Use this table for every audit. Give each check **Pass / Fail / N/A**, then report findings as **issue → evidence → Google rule → fix → priority**.

**Scoring (house method, not a Google metric):** weights are Critical 5, High 3, Medium 2, Low 1. Score = sum of weights of passed checks ÷ sum of weights of applicable checks × 100. **Gate rule: any failed Critical check means the site is "At risk" whatever the %** — fix those first, because they can block indexing or cause removal/demotion. Bands: 90–100 strong, 75–89 good, 50–74 needs work, <50 poor. Never call a score a guarantee of ranking: Google has no SEO score and guarantees nothing.

| # | Area | Check | Google rule / source | How to verify | Priority |
|---|---|---|---|---|---|
| A1 | Crawl & access | robots.txt exists at host root (each protocol+host+port), returns 200 or 404 — never 5xx/429 | robots.txt spec: 5xx/429 stops crawling 12h; >30 days cached copy | Fetch /robots.txt; Search Console robots.txt report | Critical |
| A2 | Crawl & access | robots.txt does not block important pages, CSS, JS or images needed to render | Technical requirements; JS SEO | robots.txt report; URL Inspection > Page resources | Critical |
| A3 | Crawl & access | robots.txt ≤500 KiB, UTF-8, only supported fields (user-agent, allow, disallow, sitemap) | robots.txt spec | Check file size; validator | Medium |
| A4 | Crawl & access | Important pages return HTTP 200 to Googlebot (no login wall, no geo block on US IPs) | Technical requirements | URL Inspection live test; server logs | Critical |
| A5 | Crawl & access | CDN/WAF/bot protection exempts verified Google crawlers (no CAPTCHA/403 challenge); Google-Agent allowed | Crawling CDN post; AI features guide | Logs for 403/challenge to Googlebot IPs; Crawl Stats | Critical |
| A6 | Crawl & access | No 5xx, 429, timeouts or DNS errors in Crawl Stats; host status green | HTTP status/network errors doc | Crawl Stats report > Host status | Critical |
| A7 | Crawl & access | Server responds fast and stably (crawl capacity); supports 304/ETag; gzip or br compression | Crawl budget; crawler overview | Crawl Stats avg response time; curl -I | Medium |
| A8 | Crawl & access | HTML < 2 MB incl. headers; title, meta, canonical, structured data placed early in the HTML | Googlebot 2 MB limit post | Page size check; view source order | High |
| A9 | Crawl & access | Links are crawlable <a href> with real URLs; no #fragment routing; every view has its own URL | Links; JS SEO | Rendered HTML in URL Inspection | High |
| A10 | Crawl & access | Key content appears in rendered HTML without clicks/scroll/typing; lazy-load uses viewport (not scroll events) | JS SEO; lazy-loading | URL Inspection rendered HTML/screenshot | High |
| A11 | Crawl & access | Redirects are server-side 301/308, one hop (≤3 max), no loops, no chains | Redirects doc | Crawl tool; curl -L | High |
| A12 | Crawl & access | Removed pages return 404/410 (not soft 404, not redirected to home page, not blocked in robots.txt) | 404 guidance; soft 404 | Page Indexing > Soft 404 / Not found | High |
| A13 | Crawl & access | Faceted/filter/sort/session URLs controlled (robots.txt patterns; 404 for empty combinations) | Faceted navigation doc | Crawl Stats by URL; logs | Medium |
| A14 | Crawl & access | Verify that 'Googlebot' traffic is real (rDNS + forward DNS or published IP ranges) before blocking anything | Verify crawlers | Log analysis | Low |
| B1 | Indexing | No accidental noindex (templates, staging leftovers, mobile version, X-Robots-Tag on HTML) | Robots meta | URL Inspection; crawl tool | Critical |
| B2 | Indexing | Valid <head>: no img/iframe/invalid elements before meta tags (they end the head) | Valid head requirement | View source; HTML validator | High |
| B3 | Indexing | Self-referencing absolute canonical on every indexable page, consistent with sitemap & internal links | Canonicalization | URL Inspection: user vs Google canonical | High |
| B4 | Indexing | Canonical not changed by JavaScript (same as HTML or only set by JS) | JS canonical guidance (Dec 2025) | Compare raw vs rendered HTML | Medium |
| B5 | Indexing | One preferred host: HTTPS enforced (301 + HSTS), www/non-www consolidated | Canonicalization; HTTPS | curl all variants | High |
| B6 | Indexing | Duplicates consolidated (parameters, print versions, staging) via 301 or rel=canonical — not robots.txt/noindex | Duplicate URLs | Page Indexing > Duplicate reasons | Medium |
| B7 | Indexing | XML sitemap: only canonical, 200, indexable URLs; ≤50k URLs/50 MB; lastmod only when the main content changes (a sync timestamp is not a lastmod); submitted and in robots.txt | Sitemaps | Sitemaps report: success, discovered URLs; `scripts/sitemap_inventory.py --check 20` (lastmod spread, noindex and canonical of a sample) | High |
| B8 | Indexing | Page Indexing report reviewed: 'Crawled/Discovered – not indexed', duplicates, blocked, soft 404 explained | Page Indexing report | Search Console | High |
| B9 | Indexing | Mobile version has same content, headings, links, structured data, metadata, images and alt text as desktop | Mobile-first indexing | Mobile URL Inspection; compare | Critical |
| B10 | Indexing | Private/test/staging content protected by login or noindex (not only robots.txt) | Block indexing; robots.txt | site: search; URL Inspection | High |
| B11 | Indexing | URLs: lowercase, hyphens, descriptive, minimal parameters, no session IDs | URL structure | Crawl export review | Low |
| B12 | Indexing | Indexing API only used for JobPosting/BroadcastEvent and within approved quota (spam detection applies) | Indexing API docs | API usage review | Medium |
| C1 | Spam policies | No cloaking: Googlebot and users get the same content (paywalls use paywall markup) | Spam: cloaking | Compare URL Inspection vs browser; user-agent switch | Critical |
| C2 | Spam policies | No sneaky redirects (mobile-only, referrer-based, ad-script redirects) | Spam: sneaky redirects | Test from Google results on phone; scripts audit | Critical |
| C3 | Spam policies | No hidden text/links or keyword stuffing (white text, off-screen CSS, repeated terms, city lists) | Spam: hidden text, keyword stuffing | Ctrl+A, CSS review, content review | Critical |
| C4 | Spam policies | No link schemes: no bought/sold/exchanged followed links; paid links rel=sponsored; UGC links rel=ugc | Spam: link spam | Links report; outbound link audit | Critical |
| C5 | Spam policies | No doorway pages (near-identical city/keyword pages funnelling to one destination) | Spam: doorway abuse | Template/page similarity review | Critical |
| C6 | Spam policies | No scaled content abuse: no mass pages (AI, human or mixed) made mainly to rank without added value | Spam: scaled content abuse | Content inventory: count, uniqueness, value; `scripts/sitemap_inventory.py` (URLs by page type × language vs pages with their own content) | Critical |
| C7 | Spam policies | No scraped, spun, synonymised or auto-translated-without-review content | Spam: scraping; scaled content | Duplicate-content check vs web | Critical |
| C8 | Spam policies | No site reputation abuse: third-party content not hosted to exploit the site's ranking signals (any first-party involvement) | Spam: site reputation abuse | Audit sponsored/partner/coupon/white-label sections | Critical |
| C9 | Spam policies | No expired domain abuse (bought domain repurposed for low-value content) | Spam: expired domain abuse | Domain history (Archive), topic change | Critical |
| C10 | Spam policies | Affiliate pages add original value (testing, comparisons, prices) — not thin copies of merchant text | Spam: thin affiliation | Content review | High |
| C11 | Spam policies | No back button hijacking or history manipulation (incl. from ad/library code) | Spam: malicious practices (Jun 2026) | Test back button from Google; script audit | Critical |
| C12 | Spam policies | No misleading functionality (fake tools/generators) and no scam/fake support pages | Spam: misleading functionality; scams | Manual review | Critical |
| C13 | Spam policies | No machine-generated queries or rank scraping of Google | Spam: machine-generated traffic | Tooling review | High |
| C14 | Spam policies | No policy circumvention (moving violating content to new subdomains/folders/domains) | Spam: policy circumvention | Review recent site structure changes | Critical |
| C15 | Spam policies | UGC spam controlled: moderation, rel=ugc, new-user posts noindexed, spam-term blocking, shared/utility pages noindexed by default | UGC spam prevention | site: searches for spam terms; indexing spikes | High |
| D1 | Penalties & security | Manual Actions report: 'No issues detected' (all properties/variants) | Manual Actions report | Search Console | Critical |
| D2 | Penalties & security | Security Issues report clear: no hacked content, malware, deceptive pages, harmful downloads | Security Issues report | Search Console; Safe Browsing site status | Critical |
| D3 | Penalties & security | No injected/hacked pages (site: searches for pharma, casino, foreign-language spam; unexpected URLs) | Hacked content | site:domain spam-term searches; logs | Critical |
| D4 | Penalties & security | CMS, plugins, themes and server patched; admin access hardened (2FA, SFTP/SSH) | Hacked sites prevention | Patch audit | High |
| D5 | Penalties & security | Ad networks and third-party scripts audited (no deceptive ads, redirects, back button hijacking) | Social engineering; sneaky mobile redirects | Script inventory | High |
| D6 | Penalties & security | No high volume of valid legal/copyright removals or personal-information removals against the site | Removal-based demotions | Lumen; Search Console messages | High |
| D7 | Penalties & security | Bought domain checked for past manual actions, removals and history before launch | Site moves; expired domains | Search Console after verification; Archive | Medium |
| E1 | Content quality | Content is helpful, original and people-first; passes Google's self-assessment questions | Helpful content guidance | Self-assessment per template/section | Critical |
| E2 | Content quality | Offers original information, research, analysis or first-hand experience beyond the obvious (non-commodity) | Helpful content; gen-AI optimization guide | Compare vs top results | High |
| E3 | Content quality | Clear authorship: bylines linking to author pages with real credentials; no fabricated authors or AI personas | Who/How/Why; rater guidelines | Author page audit | High |
| E4 | Content quality | About, contact and customer-service information easy to find (transactional sites: returns, support) | Rater guidelines: Low quality | Site navigation review | High |
| E5 | Content quality | YMYL content (health, money, safety, civic) accurate, sourced, reviewed by experts; matches expert consensus | Reliable information; rater guidelines | Expert review; citations | Critical |
| E6 | Content quality | No search-engine-first signs: writing to word count, chasing off-topic trends, fake freshness, unanswered promises | Helpful content warning signs | Editorial review | High |
| E7 | Content quality | Dates changed only with substantial updates; visible dates match structured data | Byline dates; helpful content | Compare edits vs dateModified; datePublished vs the record's creation date and the site's launch (no back-dated seed or import dates) | Medium |
| E8 | Content quality | Reviews show first-hand testing (photos, measurements, pros/cons, comparisons, multiple sellers) | Reviews system | Review page audit | High |
| E9 | Content quality | Titles/headlines are descriptive, not clickbait or exaggerated | Helpful content; Discover policies | Title audit | Medium |
| E10 | Content quality | Low-value sections improved, consolidated or removed (thin tag pages, empty categories, filler) | Core updates guidance; rater Low/Lowest | Content inventory vs traffic | Medium |
| E11 | Content quality | Site's primary purpose and topical focus clear; expansion into new topics done with real expertise | Helpful content; site reputation | Site structure review | Medium |
| F1 | Generative AI | AI-assisted content is fact-checked by a human, adds original value and is published at a human editorial pace | Using gen-AI content guide | Editorial workflow review | Critical |
| F2 | Generative AI | AI metadata (titles, descriptions, alt text, structured data) reviewed for accuracy | Using gen-AI content guide | Sample review | High |
| F3 | Generative AI | AI use disclosed where readers would ask 'How was this created?'; AI not listed as byline author | AI content FAQ | Page review | Medium |
| F4 | Generative AI | AI images labelled (IPTC DigitalSourceType trainedAlgorithmicMedia; C2PA where possible); Merchant Center AI labels | Image metadata; Merchant Center | Metadata check (exiftool) | Medium |
| F5 | Generative AI | No AI boilerplate left in pages ('As an AI language model', truncated endings, generic filler) | Rater guidelines 4.6.6 | site: search for AI phrases | High |
| F6 | Generative AI | No pages built per fan-out/long-tail variant; topics covered on strong consolidated pages | Gen-AI optimization guide; scaled content | URL/content inventory | High |
| F7 | Generative AI | Search generative AI control set as intended (Include = default) in Search Console Settings | Search generative AI control | Search Console > Settings | Medium |
| F8 | Generative AI | Snippet controls match goals (no unintended nosnippet / low max-snippet blocking AI Overviews) | Robots meta; AI features | Crawl for robots meta values | High |
| F9 | Generative AI | Google-Extended / AI-training preferences in robots.txt match business decision (no effect on Search) | Google-Extended; AI training control | robots.txt review | Low |
| F10 | Generative AI | Key facts in text with sources and clear dates (citable for AI Overviews/AI Mode); supported by images/video | AI features guide | Page review | Medium |
| F11 | Generative AI | Generative AI performance report reviewed (AI Overviews/AI Mode impressions; web text vs multimodal) | Gen-AI performance report | Search Console | Medium |
| F12 | Generative AI | No llms.txt/'AEO/GEO' hacks relied on; no inauthentic mention buying | Gen-AI optimization guide (myths) | Strategy review | Low |
| F13 | Generative AI | Agent-ready: Google-Agent not blocked/rate-limited, semantic HTML, accessible forms, stable flows | AI agents guidance | WAF rules; accessibility check | Low |
| G1 | On-page | Unique, descriptive <title> on every page, concise branding, matches main heading and page language | Title links | Crawl: duplicate/missing titles | High |
| G2 | On-page | Unique meta description per page summarising content (no keyword lists) | Snippets | Crawl: duplicate/missing descriptions | Medium |
| G3 | On-page | One clear main heading; logical headings describing sections | SEO starter guide | Crawl review | Low |
| G4 | On-page | Words people search with used naturally in title, heading, alt text and link text | Search Essentials best practices | Search Console queries vs page | Medium |
| G5 | On-page | Images via <img src> (not CSS background), descriptive alt text and filenames, near relevant text | Image SEO | Crawl: missing alt | Medium |
| G6 | On-page | Preferred image set (og:image / schema image), ≥1200 px wide, max-image-preview:large for Discover | Image SEO; Discover | Meta check | Medium |
| G7 | On-page | Every important page has internal links with descriptive anchor text; best pages linked from home | Links; ecommerce structure | Crawl depth / orphan report | High |
| G8 | On-page | Outbound links to sources where helpful; sponsored/ugc/nofollow used correctly | Qualify outbound links | Outbound link audit | Medium |
| G9 | On-page | Videos on dedicated watch pages, crawlable thumbnail, fetchable contentUrl, VideoObject markup | Video SEO | Video indexing report | Medium |
| H1 | Structured data | Structured data valid (Rich Results Test), matches visible content, on canonical and duplicates | Structured data general guidelines | Rich Results Test; enhancement reports | High |
| H2 | Structured data | No spammy markup: no self-serving reviews, fake/incentivized reviews, hidden content, wrong types | SD guidelines; manual action types | Markup audit | Critical |
| H3 | Structured data | WebSite markup (site name) and square favicon (≥48×48) on home page | Site names; favicon | Inspect home page | Medium |
| H4 | Structured data | Organization markup (logo ≥112×112, sameAs, contact) on home/About page | Organization | Schema validator | Low |
| H5 | Structured data | Article/BlogPosting with author (Person/Org + url), datePublished, dateModified with timezone | Article SD; byline dates | Rich Results Test | Medium |
| H6 | Structured data | BreadcrumbList matching visible breadcrumbs (shown on desktop results) | Breadcrumb SD | Rich Results Test | Low |
| H7 | Structured data | Relevant types implemented (Product/merchant listing, Recipe, Event, JobPosting, LocalBusiness, Video, Review, Forum/QAPage, ProfilePage) | SD gallery | Enhancement reports error-free | Medium |
| H8 | Structured data | No reliance on retired features (FAQ, HowTo, ClaimReview, Course Info, Estimated Salary, Learning Video, Special Announcement, Vehicle Listing, practice problem, sitelinks search box) | Simplifying results posts; changelog | Markup inventory | Low |
| H9 | Structured data | Paywalled content uses isAccessibleForFree + hasPart cssSelector | Paywall SD | Rich Results Test | High |
| I1 | Page experience | Core Web Vitals pass on real-user data: LCP ≤2.5 s, INP <200 ms, CLS <0.1 (mobile & desktop) | Core Web Vitals | CWV report; PageSpeed Insights (field) | High |
| I2 | Page experience | HTTPS everywhere with valid certificate; no mixed content | HTTPS / page experience | HTTPS report; browser console | High |
| I3 | Page experience | Responsive mobile layout with viewport meta; usable on all devices | Mobile-first | Lighthouse; manual test | High |
| I4 | Page experience | No intrusive interstitials; ads don't push down or overwhelm main content; main content distinguishable | Page experience; rater Low | Manual test on mobile | High |
| J1 | International | Separate URL per language; no auto-redirect by IP/Accept-Language; language switcher links | Multilingual sites | Test from different locales | High |
| J2 | International | hreflang reciprocal, self-referencing, valid codes, x-default; canonical in same language | hreflang | hreflang validator; Search Console | High |
| J3 | International | Translations reviewed by humans (no mass machine translation without value) | Scaled content abuse | Sample review | High |
| K1 | Ecommerce | Every product reachable via crawlable category links; paginated pages self-canonical with own URLs | Ecommerce structure; pagination | Crawl | High |
| K2 | Ecommerce | Merchant listing markup (Offer price, availability, shipping, returns) in initial HTML; matches Merchant Center feed | Merchant listing SD | Rich Results Test; Merchant Center diagnostics | High |
| K3 | Ecommerce | Variants: ProductGroup/variant markup, unique sku/gtin, preselecting URLs | Product variants | Rich Results Test | Medium |
| K4 | Ecommerce | Out-of-stock handled with availability (not deleting/404 for temporary); empty categories noindexed or 404 | Ecommerce; pausing business | Crawl review | Medium |
| K5 | Ecommerce | Merchant Center and Business Profile accurate and linked to Search Console | Ecommerce; AI features | Merchant Center; GBP | Medium |
| L1 | Discover & News | Discover policies: no clickbait/sensationalism, ads don't outweigh content, sponsorship disclosed | Discover policies | Content review | High |
| L2 | Discover & News | News transparency: dates, bylines, author bios, publisher, contact details | News/Discover transparency | Page review | High |
| L3 | Discover & News | Discover/News manual actions clear; topic expertise built per section | Discover core update Feb 2026 | Manual Actions report | Medium |
| M1 | SafeSearch | Explicit content on separate (sub)domain with rating=adult meta only on explicit pages; Googlebot can fetch video files | SafeSearch guidance | SafeSearch on/off test | High |
| N1 | Monitoring | Search Console verified for all variants (domain property), email alerts on, users have least-privilege access | Search Console | Settings > Users | High |
| N2 | Monitoring | Performance report reviewed monthly (queries, pages, countries, devices; 16-month comparisons) | Debugging traffic drops | Search Console | Medium |
| N3 | Monitoring | Algorithm updates tracked on Search Status Dashboard; changes judged ≥1 week after rollout ends | Core updates | Dashboard RSS | Medium |
| N4 | Monitoring | Analytics (GA4) installed; Google traffic identified by referer; conversions tracked | Identifying Google traffic | GA4 | Low |
| N5 | Monitoring | Site moves: URL map, 301s kept ≥1 year, Change of Address for all variants, sitemaps for old & new | Site moves | Migration checklist | High |

For drops or penalties, also walk §15A. For AI content, also walk §15B.

## Quick tick-list (short version)
**Crawl and access**
- [ ] robots.txt is at the root, under 500 KiB, returns 200 or 404 (not 5xx), and doesn't block CSS, JS or important sections. AdsBot is named if you need to block it.
- [ ] Important pages return 200. Removed pages return 404 or 410. There are no soft 404s, no redirect chains (≤3 hops), and no 5xx, 429 or DNS errors in Crawl Stats.
- [ ] The CDN, WAF or bot protection lets Googlebot, Googlebot-Image and Google-Agent through (verified by IP or rDNS). There are no geo blocks on the US.
- [ ] HTML is under 2 MB. Key content is in the initial or rendered HTML. Links are `<a href>`. There is no fragment routing.

**Indexing**
- [ ] No stray `noindex` (check templates, staging leftovers and the mobile version). The `<head>` is valid, with no `img` or `iframe` before the meta tags.
- [ ] There's a self-referencing absolute canonical, consistent with the sitemap and internal links. HTTPS is enforced with HSTS. www and non-www are consolidated with a 301.
- [ ] The XML sitemap lists only canonical 200 URLs, has an accurate `lastmod`, stays under 50k URLs or 50 MB, and is referenced in robots.txt and Search Console.
- [ ] Parameters and facets are under control (robots.txt patterns, 404 for empty combinations). No session IDs. Lowercase, hyphenated, descriptive URLs.
- [ ] Mobile content has parity with desktop (content, structured data, metadata, alt text).
- [ ] Page Indexing report: look at the reasons (Crawled/Discovered – not indexed, duplicates, soft 404, blocked).

**Content and E-E-A-T**
- [ ] Helpful, original, people-first content: no thin, scaled, scraped or doorway pages, no hidden text, no keyword stuffing.
- [ ] Clear authorship (bylines and author pages), About and contact pages, sources cited, AI use disclosed where expected, YMYL content accurate.
- [ ] No site reputation abuse (unmanaged third-party sections), no expired-domain repurposing, no paid followed links.

**On-page**
- [ ] A unique descriptive `<title>` with concise branding. A unique meta description. One clear main `<h1>`.
- [ ] Images use `<img src>`, have descriptive alt text and filenames, sit near relevant text, are compressed and in modern formats, and have a preferred `og:image` (≥1200 px for Discover with `max-image-preview:large`).
- [ ] Internal linking: every page is linked, anchor text is descriptive, the best pages are linked from the home page. Breadcrumbs are in place.
- [ ] Video has a dedicated watch page, a thumbnail, VideoObject markup, and a fetchable `contentUrl`.

**Appearance and structured data**
- [ ] WebSite structured data (site name) and favicon on the home page. Organization markup (logo, sameAs, contact). Breadcrumbs. Visible dates plus `datePublished` / `dateModified`.
- [ ] The relevant types (Product or merchant listing, Article, Recipe, Event, JobPosting, LocalBusiness, Video, Review…) are valid in the Rich Results Test, match the visible content, and have no errors in the status reports.
- [ ] No retired types being relied on (FAQ, HowTo, sitelinks search box…).

**Experience**
- [ ] Core Web Vitals pass (LCP ≤2.5 s, INP <200 ms, CLS <0.1). HTTPS. No intrusive interstitials. Ads aren't overwhelming. Main content is easy to tell apart.

**International / ecommerce / AI**
- [ ] hreflang is reciprocal, self-referencing, uses valid codes and has an x-default.
- [ ] Merchant Center feed is in sync. Return, shipping and loyalty policies are marked up or configured.
- [ ] The site is included in the Search generative AI features setting (if you want it there). Google-Extended and the snippet controls match the business's wishes.

**Monitoring**
- [ ] Search Console is verified (all variants), alerts go to email, and Manual Actions and Security Issues are clear. GA4 is set up. Review the Performance report monthly.
