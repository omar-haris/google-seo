# Search Console API (for diagnosing drops at scale)

Sources: `../sources/google-search/webmaster-tools/` (developers.google.com/webmaster-tools, copied 12 Dec 2026):
`v1/searchanalytics/query.md`, `v1/urlInspection.index/inspect.md`, `v1/urlInspection.index/UrlInspectionResult.md`,
`limits.md`, `v1/sites.md`, `v1/how-tos/all-your-data.md`, `v1/prereqs.md`, `v1/errors.md`; blog post
`blog/2026/12/search-console-api-ai-platforms.md`; `../sources/google-search/search/docs/monitor-debug/google-analytics-search-console.md`.

## Search Analytics: `searchanalytics.query`
- `siteUrl`: `https://www.example.com/`, `sc-domain:example.com`, or a platform property
  `sc-creator-profile:tiktok.com/user/xyz` (take it from `sites.list`).
- Body: `startDate`, `endDate` (YYYY-MM-DD, Pacific Time), `dimensions` (`date`, `hour`, `page`, `query`, `country`,
  `device`, `searchAppearance`), `type` (`web`, `webMultimodal` = Lens, Circle to Search and image uploads, `image`,
  `video`, `news`, `discover`, `googleNews`), `scope` (`overall` default, or `generativeAi`), `dimensionFilterGroups`
  (operators `equals`, `notEquals`, `contains`, `notContains`, `includingRegex`, `excludingRegex`; a
  `brandedClassification` filter with `BRANDED` / `NON_BRANDED`, from 21 Feb 2026, only for top-level properties
  with enough volume, not combinable with a `query` filter),
  `aggregationType`, `rowLimit` (1–25,000, default 1,000) with `startRow` for paging, `dataState` (`final` default,
  `all` for fresh data, `hourly_all`).
- `scope: generativeAi` returns clicks, impressions and CTR from AI Overviews, AI Mode and Discover AI features;
  data from 18 May 2026; no `position`, no query dimension. No rows means no generative AI impressions in the period.
- `position` is not returned for `discover`, `googleNews` or `scope: generativeAi`.
- Quotas: per site and per user 1,200 queries a minute; load quota per 10 minutes and per day. Grouping or filtering
  by page **and** query over long ranges is the most expensive.
- For a drop: query `dimensions: ["date"]` over 16 months to find the first day, then `["page"]` and `["query"]` for
  the 28 days before and after, and compare. Split by `brandedClassification`: if **branded** impressions also
  collapsed, the whole site is affected (spam judgement, manual action or indexing); if only non-branded fell, it is
  more likely a ranking or relevance change. (This reading is our method, not a Google statement.)

## URL Inspection: `urlInspection.index.inspect`
- Gives what the URL Inspection tool shows for one URL of a verified property: `verdict` (`PASS` valid, `NEUTRAL`
  excluded, `FAIL` error), `coverageState` (the Page Indexing reason as text), `robotsTxtState`, `indexingState`
  (`BLOCKED_BY_META_TAG`, `BLOCKED_BY_HTTP_HEADER`), `pageFetchState` (`SUCCESSFUL`, `SOFT_404`, `ACCESS_DENIED`,
  `ACCESS_FORBIDDEN`, `SERVER_ERROR`, `REDIRECT_ERROR`, `BLOCKED_4XX`, …), `lastCrawlTime`, `googleCanonical` vs
  `userCanonical`, `crawledAs`, `sitemap[]`, `referringUrls[]`, plus rich result and AMP results.
- Quota: **2,000 inspections a day and 600 a minute per property.**
- For a drop: inspect every URL in the sitemap (up to 2,000 a day) and count by `verdict`, `coverageState`,
  `pageFetchState` and canonical mismatch. `ACCESS_FORBIDDEN` or `SERVER_ERROR` on many URLs points to a firewall,
  bot protection or hosting limit; a `googleCanonical` that differs from yours on many pages points to canonical or
  duplicate problems; an old `lastCrawlTime` everywhere means crawling stopped.
- "Presently only the status of the version in the Google index is available; you cannot test the indexability of a
  live URL." Use the live test in the Search Console tool for that.

## Sites and sitemaps
- `sites.list` / `sites.get` return website, domain and platform properties; platform entries carry
  `platformProperty` with `platform` (YouTube, Instagram, TikTok, X) and `handle`. Adding or deleting platform
  properties through the API is not supported.
- `sitemaps.list/get/submit/delete` manage sitemaps.
- Authorisation: OAuth scope `webmasters.readonly` (or `webmasters` to change things); the user must have access to
  the property.

## Access with a service account
A server script or agent usually calls the API as a service account. It needs two things, and each one missing
gives a 403 (the steps are our setup notes; the rules are in `v1/prereqs.md` and `v1/errors.md`):
1. **The API enabled in the key's own Cloud project.** Enable "Google Search Console API" in the project that owns
   the service account key. Otherwise every call fails with 403 `accessNotConfigured` ("Your project is not
   configured to access this API"); the JSON error also says `SERVICE_DISABLED`. Enabling the API in another
   project does not help.
2. **The service account added to the property.** In Search Console, Settings > Users and permissions, add the
   service account email (`…@….iam.gserviceaccount.com`) as a user; Restricted is enough to read. "Your account must
   have the appropriate Search Console permission on a given property" (`prereqs.md`). Until then `sites.list`
   returns no such property and calls on it fail with a 403 about insufficient permission.
- Use the property's exact `siteUrl`: `sc-domain:example.com` for a Domain property, the full URL with the trailing
  slash for a URL-prefix property.

**Google Analytics cannot replace Search Console for a drop.** A Google Analytics 4 service account sees sessions on the site,
after consent: "If your site is asking users to accept tracking, and users opt out, that can skew Google Analytics
data". It has no impressions, positions or queries. Search Console "focuses on activity that happened before a person
arrived at your website from Google Search" (`google-analytics-search-console.md`), and a drop in Search shows first
in impressions. Get Search Console access before diagnosing.
