<!-- source: https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms -->
Wednesday, December 9, 2026


Today, we're bringing generative AI performance data and platform properties to the
[Search Console API](https://developers.google.com/webmaster-tools). Following
[last week's Search Console reporting updates](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights.md.txt),
this release brings two of the most requested capabilities from the Search ecosystem into the API
so developers, SEOs, and creators can work with this data programmatically.


As Google Search evolves, we're continuing to invest in the Search Console API to make performance
data more accessible and useful at scale. Whether you're building third-party tools, managing
dashboard pipelines, or tracking content across websites and social channels, these additions
bring new reporting capabilities directly into your existing integrations.

## Generative AI performance data in the Search Analytics API


You can now pull generative AI performance data directly from the
[Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query.md.txt)
using a new optional `scope` parameter. Setting `scope` to
`generativeAi` returns clicks, impressions, and CTR from generative AI features (such
as AI Overviews and AI Mode in Search, or generative AI features in Discover) for the requested
search type, matching the
[Search](https://support.google.com/webmasters/answer/16984139)
and
[Discover](https://support.google.com/webmasters/answer/16983858)
generative AI performance reports in Search Console.


Your existing API integrations will keep working without any changes. Generative AI data is
available for Web text-based, Web multimodal, and Discover search types, with historical data
going back to May 18, 2026. As in Search Console, average position and query-level breakdowns
aren't included; supported dimensions and filters match the Search and Discover generative AI
reports (see the Help Center documentation linked previously for details).

Here are three ways you can use generative AI data in the API:

- **Automate generative AI reporting at scale**: Pull clicks, impressions, and CTR by page, country, device, or date into your internal dashboards, or scheduled alerts without manual exports.
- **Compare generative AI performance across countries and site sections**: Filter or group by country and page to compare how different regional versions or content sections of your site perform in generative AI features over time.
- **Track performance across text, visual, and Discover AI experiences**: Combine generative AI with web, web multimodal, and discover to monitor how audiences discover your content across different Search and Discover surfaces.

### Sample API request


For example, this request pulls clicks, impressions, and CTR for your top pages in Search
generative AI features over a month:

```
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "rowLimit": 10
}
```

### Sample API response

```
{
  "rows": [
    {
      "keys": ["https://example.com/guide"],
      "clicks": 420,
      "impressions": 12500,
      "ctr": 0.0336
    },
    {
      "keys": ["https://example.com/overview"],
      "clicks": 185,
      "impressions": 5000,
      "ctr": 0.037
    }
  ],
  "responseAggregationType": "byPage"
}
```


Just like with Discover and Google News, if a property has no generative AI impressions for the
requested period, the response won't include any rows.

## Platform properties in the Search Analytics and Sites API


Earlier this year, we introduced
[platform properties](https://developers.google.com/search/blog/2026/07/search-console-social-video-platforms.md.txt) so site
owners and creators can measure how their Instagram, TikTok, X, and YouTube content performs on
Google Search. Starting today, platform properties are supported in Search Console APIs and will
also be included in the
[bulk data export to BigQuery](https://support.google.com/webmasters/answer/12917675).


Platform properties work with the existing
[Sites API](https://developers.google.com/webmaster-tools/v1/sites.md.txt) and
[Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query.md.txt)
methods. To query a platform property, pass the `siteUrl` returned by the Sites API
(which uses the `sc-creator-profile:` prefix) into `searchanalytics.query`,
just like you do for a website or domain property. Starting on day one, you can pull Search,
Discover, and News performance alongside the new generative AI performance data. Historical data
is available from the date the platform property was verified in Search Console.


In `sites.list` and `sites.get`, each platform property entry now includes
an optional `platformProperty` object with its `platform` (YouTube,
Instagram, TikTok, or X) and account `handle` (when available). This lets tools display
a recognizable name instead of an internal channel or profile ID. Website and domain entries
remain unchanged. Adding and deleting properties is currently not supported in Platform
properties.

Here are three ways you can use platform properties with the API:

- **Discover properties and automate tracking at scale** : Use `sites.list` to automatically find all verified website and platform properties in an account (including each platform name and handle), then schedule automated performance reporting across every property you manage.
- **Combine related website and social properties in one view**: When a business or creator has both a website and social channels, pull Search, Discover, and generative AI performance across those properties into a single dashboard to see their combined Search footprint.
- **Run deeper content analysis in BigQuery**: Enable bulk data export for platform properties in Search Console settings to export daily performance data into BigQuery and join Search metrics with your publishing calendar, content categories, or campaign data.

## Getting started and feedback


For full parameter details, supported values, and examples, check the updated
[Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query.md.txt),
[Sites API](https://developers.google.com/webmaster-tools/v1/sites.md.txt), and
[platform properties](https://support.google.com/webmasters/answer/17148418)
documentation.


We hope these additions make it easier to automate your reporting and explore how audiences find
your content across Google Search. If you have questions or feedback, reach out to us on
[LinkedIn](https://www.linkedin.com/showcase/googlesearchcentral/)
or post in the
[Google Search Central Community](https://support.google.com/webmasters/threads?thread_filter=(category:search_console)).


Posted by [Daniel Waisberg](https://developers.google.com/search/blog/authors/daniel-waisberg.md.txt), Search Advocate