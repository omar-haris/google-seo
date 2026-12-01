<!-- source: https://developers.google.com/search/blog/2022/05/spring-cleaning-sitemap-extensions -->
# Spring cleaning: some sitemap extension tags are going away

Friday, May 06, 2022


Over the years, we introduced a number of tags and tag attributes for Google sitemap extensions,
specifically the [Image](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) and
[Video](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) extensions. Most of these tags
were added to allow site owners to deliver data more easily to Search.


Upon evaluating the value of the Google sitemap extension tags, we decided to officially deprecate
some tags and attributes, and remove them from our documentation. The deprecated tags will have no
effect on indexing and search features after August 6, 2022.


If you are a sitemap plugin developer or manage your own sitemaps, there's no immediate action
required; you can leave these tags and attributes in place without drawbacks. In the future,
Search Console may show warnings once these updates are included in the next schema versions of
the [Image](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) and
[Video](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) extensions.


The following tags and attributes are affected:

| Sitemap extension | Deprecated XML tag or attribute | Recommendation |
|---|---|---|
| [Image sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) | `caption` | Follow our [images best practices](https://developers.google.com/search/docs/appearance/google-images#use-descriptive-alt-text). |
| [Image sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) | `geo_location` | Follow our [images best practices](https://developers.google.com/search/docs/appearance/google-images#use-descriptive-alt-text). |
| [Image sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) | `title` | Follow our [images best practices](https://developers.google.com/search/docs/appearance/google-images#use-descriptive-alt-text). |
| [Image sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) | `license` | Continue using [IPTC metadata](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata) for providing licensing data. |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `category` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `player_loc[@allow_embed]` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `player_loc[@allow_embed]` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `player_loc[@autoplay]` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `gallery_loc` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `price[@all]` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |
| [Video sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) | `tvshow[@all]` | Follow our [video best practices](https://developers.google.com/search/docs/appearance/video). |


By simplifying sitemap extensions, we hope you can also reduce complexity of your codebases, and
sitemaps will be less cluttered in general. If you have questions or comments, check out our
[sitemaps documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), or catch us on
[Twitter](https://twitter.com/googlesearchc) or in the
[Search Central forums](https://support.google.com/webmasters/community).

Posted by
[Gary Illyes](https://garyillyes.com/+), Search Team