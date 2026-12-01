<!-- source: https://developers.google.com/search/blog/2019/05/the-new-evergreen-googlebot -->
# The new evergreen Googlebot

Tuesday, May 07, 2019


Googlebot is the crawler that visits web pages to include them within Google Search index. The
number one question we got from the community at events and social media was if we could make
Googlebot evergreen with the latest Chromium. Today, we are happy to announce that Googlebot now
runs the latest Chromium rendering engine (74 at the time of this post) when rendering pages for
Search. Moving forward, Googlebot will regularly update its rendering engine to ensure support for
latest web platform features.
[Video](https://www.youtube.com/watch?v=Ey0N1Ry0BPM)

## What that means for you

Compared to the previous version, Googlebot now supports 1000+ new features, like:

- ES6 and newer JavaScript features
- [IntersectionObserver for lazy-loading](https://developers.google.com/web/fundamentals/performance/lazy-loading-guidance/images-and-video#lazy_loading_images)
- [Web Components v1 APIs](https://developers.google.com/web/fundamentals/web-components)


You should check if you're transpiling or use polyfills specifically for Googlebot and if so,
evaluate if this is still necessary. There are still some limitations, so check our
[troubleshooter for JavaScript-related issues](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript)
and the
[video series on JavaScript SEO](https://www.youtube.com/watch?v=wSwzfEn5-6A&list=PLKoqnv2vTMUPOalM1zuWDP9OQl851WMM9).


Any thoughts on this? Talk to us on
[Twitter](https://twitter.com/googlesearchc), the
[webmaster forums](https://support.google.com/webmasters/community/?gpf=%23!forum/webmasters),
or join us for the [online office hours](https://developers.google.com/search/events/join-office-hours).


Posted by
[Martin Splitt](https://50linesofco.de), friendly internet
fairy at the Webmasters Trends Analyst team