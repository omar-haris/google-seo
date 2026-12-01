<!-- source: https://developers.google.com/search/blog/2007/12/introducing-video-sitemaps -->
# Introducing Video Sitemaps

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). Read the up-to-date [Video sitemaps documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps).

Monday, December 17, 2007


In our effort to help users search all the world's public videos, the Google Video team joined the
Sitemaps folks to introduce Video Sitemaps---an extension of the
[Sitemap Protocol](https://sitemaps.org/protocol.html) that
helps make your videos more searchable via
[Google Video Search](https://video.google.com/). By submitting
this video-specific Sitemap in addition to your standard Sitemap, you can specify all the video
files on your site, along with relevant metadata. Here's an example:

```
<urlset xmlns="https://www.sitemaps.org/schemas/sitemap/0.9"
           xmlns:video="https://www.google.com/schemas/sitemap-video/1.0">
  <url>
    <loc>https://www.example.com/videos/some_video_landing_page.html</loc>
    <video:video>
      <video:content_loc>https://www.example.com/video123.flv</video:content_loc>
      <video:player_loc allow_embed="yes">
        https://www.example.com/videoplayer.swf?video=123
      </video:player_loc>
      <video:title>My funny video</video:title>
      <video:thumbnail_loc>https://www.example.com/thumbs/123.jpg</video:thumbnail_loc>
    </video:video>
  </url>
  <url>
    <loc>https://www.example.com/videos/some_other_video_landing_page.html</loc>
    <video:video>
      <video:content_loc>https://www.example.com/videos/video1.mpg</video:content_loc>
      <video:description>A really awesome video</video:description>
    </video:video>
  </url>
</urlset>
```


To get started,
[create a Video Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps),
sign into
[Google Webmaster Tools](https://search.google.com/search-console),
and add the Video Sitemap to your account.


John Fisher-Ogden, Software Engineer, and Amy Wu, Associate Product Manager