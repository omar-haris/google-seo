<!-- source: https://developers.google.com/search/blog/2019/08/minor-cleaning-up-in-search-console-api -->
# Minor cleaning up in the Search Console API

Monday, August 26, 2019


With the move to the
[new Search Console](https://support.google.com/webmasters/answer/7451491),
we've decided to clean up some parts of the Search Console API as well. In the
[Search Analytics API](https://developers.google.com/webmaster-tools/search-console-api-original/v3/searchanalytics),
going forward we'll no longer support these Android app search appearance types:

- Is Install
- Is App Universal
- Is Opened


Since these appearance types are no longer used in the UI, they haven't been populated with data
recently. Going forward, we won't be showing these types at all through the API.


Additionally, for the
[Sitemaps API](https://developers.google.com/webmaster-tools/search-console-api-original/v3/sitemaps),
we're no longer populating data on indexing status of submitted sitemap files in the "Indexed"
field.


We're still committed to the Search Console API. In particular, we're working on updating the
Search Console API to the new Search Console. We don't have any specific timeframes to share at
the moment, but stay tuned to find out more!

Posted by [Ziv Hodak](https://developers.google.com/search/blog/authors/ziv-hodak), Search Console product manager