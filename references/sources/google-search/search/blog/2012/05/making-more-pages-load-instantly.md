<!-- source: https://developers.google.com/search/blog/2012/05/making-more-pages-load-instantly -->
# Making more pages load instantly

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

Thursday, May 17, 2012


At Google we're obsessed with speed. We've long known that even seemingly minor speed increases
can have
[surprisingly large impacts](https://googleresearch.blogspot.com/2009/06/speed-matters.html)
on user engagement and happiness. About a year ago we
[rolled out Instant Pages](https://developers.google.com/search/blog/2011/06/announcing-instant-pages) in pursuit of
that goal. Instant Pages makes use of prerendering technology in Chrome to make your site appear
to load instantly in some cases, with no need for any extra work on your part. Here's a video of
it in action:
[Video](https://www.youtube.com/watch?v=_Jn93FDx9oI)


We've been closely watching performance and listening to webmaster feedback. Since Instant Pages
rolled out we've saved more than a thousand years of ours users' time. We're very happy with the
results so far, and we'll be gradually increasing how often we trigger the feature.


In the vast majority of cases, webmasters don't have to do anything for their sites to work
correctly with prerendering. As we mentioned in our
[initial announcement of Instant Pages](https://developers.google.com/search/blog/2011/06/announcing-instant-pages),
search traffic will be measured in Webmaster Tools just like before this feature: only results the
user visits will be counted. If your site keeps track of pageviews on its own, you might be
interested in the
[Page Visibility API](https://developers.google.com/chrome/whitepapers/pagevisibility), which
allows you to detect when prerendering is occurring and factor those out of your statistics. If
you use an ads or analytics package, check with them to see if their solution is already
prerender-aware; if it is, in many cases you won't need to make any changes at all. If you're
interested in triggering Chrome's prerendering within your own site, see the
[Prerendering in Chrome](https://developers.google.com/chrome/whitepapers/prerender) article.


Instant Pages means that users arrive at your site happier and more engaged, which is great for
everyone.


Posted by
[Ziga Mahkovec](https://plus.google.com/102497646948960935530/about)
- Software Engineer, Instant Pages