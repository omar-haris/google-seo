<!-- source: https://developers.google.com/search/blog/2010/08/video-sitemaps-understanding-location -->
# Video Sitemaps: Understanding location tags

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). Read the up-to-date [video sitemaps documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps).

Monday, August 16, 2010


If you want to add video information to a Sitemap or mRSS feed you must specify the location of
the video. This means you must include one of two tags, either the
`video:player_loc` or `video:content_loc`. In the case of an mRSS feed,
these equivalent tags are `media:player` or `media:content`, respectively.
We need this information to verify that there is actually a live video on your landing page and
to extract metadata and signals from the video bytes for ranking. If one of these tags is not
included we will not be able to verify the video and your Sitemap/mRSS feed will not be crawled.
To reduce confusion, here is some more detail about these elements.

## Video Locations Defined

- **Player Location/URL:** the player (for example, .swf) URL with corresponding arguments that load and play the actual video.
- **Content Location/URL:** the actual raw video bytes (for example, .flv, .avi) containing the video content.

## The Requirements


One of either the player `video:player_loc` or content `video:content_loc`
location is required. However, we strongly suggest you provide both, as they each serve distinct
purposes: player location is primarily used to help verify that a video exists on the page, and
content location helps us extract more signals and metadata to accurately rank your videos.

## URL extensions at a glance

|---|---|---|
| **Sitemap:** | **mRSS:** | **Contents:** |
| `<loc>` | `<link />` | The playpage URL |
| `<video:player_loc>` | `<media:player>`(url attribute) | The SWF URL |
| `<video:content_loc>` | `<media:content>` (url attribute) | The FLV or other raw video URL |


Note, that all URLs should be unique (every URL in your entire Video Sitemap and mRSS feed should
be unique).


If you would like to better ensure that only Googlebot accesses your content, you can perform a
[reverse DNS lookup](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot).


For more information on Google Videos please visit our
[Help Center](https://developers.google.com/search/docs/appearance/video),
and to post questions and search for answers check out our
[Help Forum](https://support.google.com/webmasters/community/thread?tid=5216d9b9a700866a).

Posted by Nelson Lee, Product Manager, Video Search