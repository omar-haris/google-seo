<!-- source: https://developers.google.com/search/blog/2011/03/introducing-page-speed-online-with -->
# Introducing Page Speed Online, with mobile support

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

Thursday, March 31, 2011


At Google, we're striving to make the whole web fast. As part of that effort, we're launching a
new web-based tool in Google Labs,
[Page Speed Online](https://pagespeed.googlelabs.com/),
which analyzes the performance of web pages and gives specific suggestions for making them faster.
Page Speed Online is available from any browser, at any time. This allows website owners to get
immediate access to Page Speed performance suggestions so they can make their pages faster.


In addition, we've added a new feature: the ability to get Page Speed suggestions customized for
the mobile version of a page, specifically smartphones. Due to the relatively limited CPU
capabilities of mobile devices, the high round-trip times of mobile networks, and rapid growth
of mobile usage, understanding and optimizing for mobile performance is even more critical than
for the desktop, so Page Speed Online now allows you to easily analyze and optimize your site for
mobile performance. The mobile recommendations are tuned for the unique characteristics of mobile
devices, and contain several best practices that go beyond the recommendations for desktop
browsers, in order to create a faster mobile experience. New mobile-targeted best practices
include
[eliminating uncacheable landing page redirects](https://code.google.com/speed/page-speed/docs/mobile.html#CacheLandingPageRedirects)
and
[reducing the amount of JavaScript parsed during the page load](https://code.google.com/speed/page-speed/docs/mobile.html#DeferParsingJS),
two common issues that slow down mobile pages today.
![The PageSpeed online site](https://developers.google.com/static/search/blog/images/archived_1_Google_2BChromeScreenSnapz003.png)


Page Speed Online is powered by the same
[Page Speed SDK](https://groups.google.com/group/page-speed-discuss/browse_thread/thread/ea344d570594e0e1)
that powers the Chrome and Firefox extensions and
[webpagetest.org](https://www.webpagetest.org/).


Please give [Page Speed Online](https://pagespeed.googlelabs.com/)
a try. We're eager to hear your feedback on our
[mailing list](https://groups.google.com/group/page-speed-discuss/)
and how you're using it to optimize your site.


Posted by
[Andrew Oates](https://profiles.google.com/andrewoates/about)
and
[Richard Rabbat](https://plus.google.com/106992973003627941930/about),
Page Speed team