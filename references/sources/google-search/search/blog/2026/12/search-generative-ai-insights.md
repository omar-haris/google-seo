<!-- source: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights -->
# Deeper insights into your Search generative AI and property group performance in Search Console

Tuesday, December 1, 2026


With AI in Search, people are bringing more nuanced and specific questions to Google, while
increasingly seeking out content across a range of media formats and from sources they trust. To
help publishers, brands, and creators get discovered, we have been building new reporting tools
in Search Console that provide clearer visibility into how people find their content on Google
Search.


Earlier this year, we introduced dedicated
[Search generative AI performance reports](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports.md.txt)
in Search Console to help you understand how often your content appears in generative AI features
on Search and Discover. We also launched
[platform properties](https://developers.google.com/search/blog/2026/07/search-console-social-video-platforms.md.txt) so
you can measure your social and video content performance on Google Search.


Today, we're expanding on these capabilities with four Search Console updates. Our goal is to give
you a more complete view of how your audiences discover and engage with your content across
Google's generative AI experiences and across your broader web presence:

- **AI query groups and impression share**: Understand what users are searching for when your property appears in Search generative AI features through a list of query groups, along with your impression share for each query group.
- **AI clicks and CTR**: See how many clicks your content receives from generative AI features in Search and Discover, alongside impressions and click-through rate (CTR).
- **Generative AI reporting for platform properties**: Track how your YouTube, Instagram, TikTok, and X content performs in generative AI features on Search and Discover.
- **Unified overview with property groups**: View a unified overview of your total Google Search traffic and generative AI performance across your related website, social, and video channels in one place.

## Search generative AI query groups and impression share


AI-driven searches tend to be longer, more conversational, and unique to each person. Because so
many of these queries are one-of-a-kind, we can't expose individual queries while meeting our
[strict privacy standards](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive.md.txt#privacy-filtering).


To help you understand what users are searching when you appear in an AI Overviews or AI Mode
response, we are updating the Queries leading to your site section in the
[Search Console Insights report](https://search.google.com/search-console/performance/insights).
This section is now organized into two cards: All search results (showing your top and trending
query groups across Search) and a new Generative AI features card.
![Generative AI features queries leading to your site in the Search Console Insights report](https://developers.google.com/static/search/blog/images/query-groups-closeup.png) Generative AI features queries leading to your site in the Search Console Insights report


For properties that appear in Search generative AI features, the new card groups semantically
similar queries together into top, trending up, and trending down query groups. For each group,
you can see two metrics:

- **Impressions**: The total number of impressions your property received in Search generative AI features across the queries in that group.
- **Impression share**: The percentage of Search generative AI responses for a specific query group that included at least one link to your property, out of all generative AI responses for the queries in that group on Google Search. Impression share is displayed as a 5-segment range (0--20%, 20--40%, 40--60%, 60--80%, 80--100%) for query groups with more than 100 impressions.

> [!NOTE]
> We are rolling out the generative AI features query groups card gradually to a global subset of properties first so we can gather feedback and refine the experience before expanding it more broadly.

## Clicks and CTR in the generative AI performance reports


When we first launched the generative AI performance reports for Search results (including
[AI Overviews](https://support.google.com/websearch/answer/14901683)
and [AI Mode](https://support.google.com/websearch/answer/16011537))
and [Discover](https://support.google.com/webmasters/answer/16983858),
the reports focused on impressions. Starting today, we are adding clicks and average CTR to both
reports.
![Generative AI features performance report in Search Console showing Clicks, Impressions, and Average CTR](https://developers.google.com/static/search/blog/images/san-genai-web-fullnav.png) Generative AI features performance report in Search Console showing Clicks, Impressions, and Average CTR


Just like in the main Performance report, you can toggle **Total clicks, Total impressions, and
Average CTR** above the chart and slice your generative AI traffic across dimensions.

> [!IMPORTANT]
> To help you get the most out of these reports, we've added tips to our guide on optimizing for generative AI features, like how to spot consistently visible pages, find examples of pages with high CTR, and check your impression share for topics that matter to your business. Learn more about [how to measure visibility in generative AI features with Search Console](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide.md.txt#measure-visibility-in-generative-ai-features-with-search-console).

## Generative AI reporting for platform properties


Starting today, we are bringing generative AI features reporting to
[platform properties](https://support.google.com/webmasters/answer/17148418)
as well, including your Instagram, TikTok, X, and YouTube content. Owners of verified platform
properties can now access the generative AI features performance reports (including clicks,
impressions, and CTR across Search results and Discover) and, as the Insights update rolls out,
you'll see generative AI features query groups and impression share in your Insights report.

> [!IMPORTANT]
> For practical guidance on putting this data to work across your social and video channels (including tips on spotting trending queries, comparing content formats, and analyzing cross-platform performance), check out our updated guide on [analyzing your social and video platform content performance in Search Console](https://developers.google.com/search/docs/monitor-debug/analyze-social-video-content.md.txt).

## Cross-property performance with property groups


Publishers, brands, and creators often reach their audiences across a website and multiple social
and video platforms at the same time. While tracking your performance on Search for each property
individually is useful, many brands also want a consolidated view of how they perform across
Google Search as a whole.


To make this easier, we are introducing property groups in Search Console. When your Search
Console account includes verified web and platform properties that relate to the same brand or
name, Search Console automatically organizes them into a property group at the top of your
property selector drop-down.
![Property groups cross-property overview report](https://developers.google.com/static/search/blog/images/property-groups-overview.png) Property groups cross-property overview report


Selecting a property group opens a unified overview report with two sections:

- **Total performance on Google Search**: A consolidated view of total clicks and total impressions across all properties in the group (combining traffic across Search results, Discover, and Google News).
- **Search generative AI features**: A unified view of your brand's total clicks and impressions in Search generative AI features across all properties in the group, along with a per-property contribution breakdown.

> [!NOTE]
> In this initial release, property groups are created automatically for accounts that have at least two related verified properties (including at least one platform property). We are rolling out property groups gradually to an initial subset of users so we can evaluate grouping quality and gather feedback on the experience. Learn more in our [help center documentation on property groups](https://support.google.com/webmasters/answer/18965102).

## Tell us what you think


As always, we value your feedback as we continue building tools to help you understand and grow
your presence on Google Search. Please share your thoughts using the Submit feedback button in
Search Console or in the
[Google Search Central Community](https://support.google.com/webmasters/threads?thread_filter=(category:search_console)).


Posted by [Moshe Samet](https://developers.google.com/search/blog/authors/moshe-samet.md.txt), Product Manager Lead,
Search Console, and [Hillel Maoz](https://developers.google.com/search/blog/authors/hillel-maoz.md.txt), Search Ecosystem
Tools Engineering Lead