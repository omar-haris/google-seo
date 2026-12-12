# Link map: the spam sources and where the skill covers each link

Built 12 Dec 2026 from the five pages below (depth 0), every link on them (depth 1) and every link on those pages
(depth 2). Rebuild after a refresh. "local only" = copied, but not in the public repository (not openly licensed).
Result: every Google Search page at depth 1 and 2 is either copied, an old URL that redirects to a copied page, or
covered by a note. What is left out is outside Google Search (papers, other Google products, other sites), help for
searchers rather than site owners, and forum threads.

## Start pages

- https://developers.google.com/search/docs/ranking/spam-updates → `sources/google-search/search/docs/ranking/spam-updates.md`
- https://www.google.com/search/howsearchworks/how-search-works/detecting-spam/ → `sources/google-help-other/howsearchworks/how-search-works-detecting-spam.md` (local only)
- https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms → `sources/google-search/search/blog/2026/12/search-console-api-ai-platforms.md`
- https://developers.google.com/search/blog/2022/04/webspam-report-2021 → `sources/google-search/search/blog/2022/04/webspam-report-2021.md`
- https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history → notes: dashboard history note; feed used by `scripts/ranking_updates.py`

## Depth 1: every link on the start pages

| Link | From | Where it is in the skill |
|---|---|---|
| https://developers.google.com/search/docs/essentials/spam-policies | spam-updates | `sources/google-search/search/docs/essentials/spam-policies.md` |
| https://support.google.com/webmasters/answer/9044175 | detecting-spam | `sources/search-console-help/answer/9044175.md` (local only) |
| https://support.google.com/webmasters/answer/35843 | detecting-spam | `sources/search-console-help/answer/35843.md` (local only) |
| https://infolab.stanford.edu/~backrub/google.html | detecting-spam | outside Google Search docs (not copied) |
| https://developers.google.com/search/docs/advanced/guidelines/link-schemes | detecting-spam | redirects to `sources/google-search/search/docs/essentials/spam-policies.md` |
| https://developers.google.com/search/blog/2023/04/webspam-report-2022 | detecting-spam | `sources/google-search/search/blog/2023/04/webspam-report-2022.md` |
| https://www.google.com/search/howsearchworks/how-search-works/rigorous-testing/ | detecting-spam | `sources/google-help-other/howsearchworks/how-search-works-rigorous-testing.md` (local only) |
| https://www.google.com/search/howsearchworks/how-search-works/ranking-results/ | detecting-spam | `sources/google-help-other/howsearchworks/how-search-works-ranking-results.md` (local only) |
| https://www.google.com/search/howsearchworks/how-search-works/organizing-information/ | detecting-spam | `sources/google-help-other/howsearchworks/how-search-works-organizing-information.md` (local only) |
| https://developers.google.com/webmaster-tools | search-console-api-ai-platforms | `sources/google-search/webmaster-tools.md` |
| https://developers.google.com/search/blog/2026/12/search-generative-ai-insights | search-console-api-ai-platforms | `sources/google-search/search/blog/2026/12/search-generative-ai-insights.md` |
| https://developers.google.com/webmaster-tools/v1/searchanalytics/query | search-console-api-ai-platforms | `sources/google-search/webmaster-tools/v1/searchanalytics/query.md` |
| https://support.google.com/webmasters/answer/16984139 | search-console-api-ai-platforms | `sources/search-console-help/answer/16984139.md` (local only) |
| https://support.google.com/webmasters/answer/16983858 | search-console-api-ai-platforms | `sources/search-console-help/answer/16983858.md` (local only) |
| https://developers.google.com/search/blog/2026/07/search-console-social-video-platforms | search-console-api-ai-platforms | `sources/google-search/search/blog/2026/07/search-console-social-video-platforms.md` |
| https://support.google.com/webmasters/answer/12917675 | search-console-api-ai-platforms | `sources/search-console-help/answer/12917675.md` (local only) |
| https://developers.google.com/webmaster-tools/v1/sites | search-console-api-ai-platforms | `sources/google-search/webmaster-tools/v1/sites.md` |
| https://support.google.com/webmasters/answer/17148418 | search-console-api-ai-platforms | `sources/search-console-help/answer/17148418.md` (local only) |
| https://www.linkedin.com/showcase/googlesearchcentral | search-console-api-ai-platforms | outside Google Search docs (not copied) |
| https://support.google.com/webmasters/threads | search-console-api-ai-platforms | Help Community list (owners' reports, not Google docs); 7 drop threads read, summarised in guide 20, 20.4b |
| https://developers.google.com/search/blog/authors/daniel-waisberg | search-console-api-ai-platforms | `sources/google-search/search/blog/authors/daniel-waisberg.md` |
| https://blog.google/products/search/year-in-search-2021 | webspam-report-2021 | not copied (not about Search quality or spam) |
| https://developers.google.com/search/blog/2020/06/how-we-fought-search-spam-on-google | webspam-report-2021 | `sources/google-search/search/blog/2020/06/how-we-fought-search-spam-on-google.md` |
| https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update | webspam-report-2021 | `sources/google-search/search/blog/2021/07/link-tagging-and-link-spam-update.md` |
| https://www.ftc.gov/news-events/news/press-releases/2022/02/new-data-shows-ftc-received-28-million-fraud-reports-consumers-2021-0 | webspam-report-2021 | outside Google Search docs (not copied) |
| https://developers.google.com/search/blog/2021/04/how-we-fought-search-spam-2020 | webspam-report-2021 | `sources/google-search/search/blog/2021/04/how-we-fought-search-spam-2020.md` |
| https://blog.google/products/search/improving-search-better-protect-people-harassment | webspam-report-2021 | not copied (not about Search quality or spam) |
| https://developers.google.com/search/docs/advanced/guidelines/overview | webspam-report-2021 | redirects to `sources/google-search/search/docs/essentials.md` |
| https://developers.google.com/search/blog/2021/12/product-reviews-update-and-your-site | webspam-report-2021 | `sources/google-search/search/blog/2021/12/product-reviews-update-and-your-site.md` |
| https://support.google.com/websearch/answer/3338405 | webspam-report-2021 | `sources/google-help-other/websearch/answer/3338405.md` (local only) |
| https://status.search.google.com/ | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://status.search.google.com/summary | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://developers.google.com/search/help | history | `sources/google-search/search/help.md` |
| https://developers.google.com/search/help/status-dashboard | history | `sources/google-search/search/help/status-dashboard.md` |
| https://status.search.google.com/incidents/heo3hA3QQ3rnMjqxFW5z | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/LEubPCm2octf2uMqCFKE | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/YUX1peHev5a4fkxLDiUQ | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/wdAXJk6LRRihEjpzEeWE | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/7eTbAa2jWdToLkraZj5y | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/VbnSXAH4SmEcxPtx4YSD | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/mYbNTqV1ytDc2fA8hUz4 | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/DsirqJ1gpPRgVQeccPRv | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/a7Aainy6E9rZsmfq82xt | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/riq1AuqETW46NfBCe5NT | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/zpmwuSwifjDjfrVdaZUx | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/UUq2WSouY7PhSm8zvtD1 | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/V9nDKuo6nWKh2ThBALgA | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/G7rp11wqTaTGn6JjiPF3 | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/42XCLGtpuCZkzqe4dc6S | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/gVx6b2o78zke7GrMidGy | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/QdUeCQx3LRVbzQ3E7FiD | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/iXz2PJfodvyjaVUeqxZE | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/1jW2F89qC2NxJBWGiKxE | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/VqRTcmyQCwfpuYeaVNfn | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/WtY1CQgfqrr2cjxKbyUk | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/VKyoS53ULWzSp8BoDxqk | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/fCUAy6TvbDMkkLAGcwkj | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/NzcEhGMDhbQEdXCS35xL | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/53diuQvcEsgzqXTPBb8p | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/nBtYtBeex4GYBbdDS2LX | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/5XRfC46rorevFt8yN8iR | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/Cou8Tr74r7EXNthuEsaG | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/NDjZ11MEUJb5i62hy5aN | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/CxXUEK28vCKqkNocPhKR | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/XMdX5PmbMvKW4fv3CRvn | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/SAeYuxVSo39HHotQNXHr | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/ZYwuBXDhkwaoop2V5epM | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/Y2Cg5k2xLJvfNqR58kEt | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/sbKc4YSptrSxcUZFDKwU | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/Xiid524od7fpCak86sNS | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/GHwLLtDS64a7nDng8xhD | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/iYWoNu4QXRsQUrzxrbLv | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/incidents/zDCQR5mxLU3ZrQeQvwqN | history | notes: `06-ranking/search-status-dashboard-ranking-update-history.md` |
| https://status.search.google.com/en/feed.atom | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://status.search.google.com/incidents.json | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://status.search.google.com/incidents.schema.json | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://status.search.google.com/products.json | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://status.search.google.com/products.schema.json | history | notes: dashboard history note; feed used by `scripts/ranking_updates.py` |
| https://policies.google.com/privacy | history | outside Google Search docs (not copied) |

## Depth 2: links on those pages

| Status | Links |
|---|---|
| In the public copy | 69 |
| Copied, local only | 38 |
| Old URL, redirects to a copied page | 25 |
| Covered by notes | 5 |
| Old help URL, topic covered by docs pages | 11 |
| Help Community thread, help home or contact form | 28 |
| Google page, not about Search quality or spam | 35 |
| Outside Google Search docs | 82 |
