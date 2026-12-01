<!-- source: https://developers.google.com/search/blog/2014/07/promoting-modern-websites-for-modern -->
# Promoting modern websites for modern devices in Google search results

Tuesday, July 15, 2014

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). This search label has been deprecated.


A common annoyance for web users is when websites require browser technologies that are not
supported by their device. When users access such pages, they may see nothing but a blank space or
miss out a large portion of the page's contents.


Starting today in our English search results in the US, we will indicate to searchers when our
algorithms detect pages that may not work on their devices. For example, Adobe Flash is not
supported on iOS devices or on Android versions 4.1 and higher, and a page whose contents are
mostly Flash may be noted like this:
![](https://developers.google.com/static/search/blog/images/import/970164be6d4109aa22ba68217b2426c6.png)

## Developing modern multi-device websites


Fortunately, making websites that work on all modern devices is not that hard: websites can use
HTML5 since it is universally supported, sometimes exclusively, by all devices. To help webmasters
build websites that work on all types of devices regardless of the type of content they wish to
serve, we recently
[announced](https://googledevelopers.blogspot.com/2014/06/web-fundamentals-and-web-starter-kit.html)
two resources:

- [Web Fundamentals](https://developers.google.com/web/fundamentals): a curated source for modern best practices.
- [Web Starter Kit](https://github.com/google/web-starter-kit/): a starter framework supporting the Web Fundamentals best practices out of the box.


By following the best practices described in Web Fundamentals you can build a
[responsive web design](https://developers.google.com/web/fundamentals/layouts), which has long been
[Google's recommendation](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
for search-friendly sites. Be sure not to block crawling of any Googlebot of the page assets
(CSS, JavaScript, and images) using robots.txt or otherwise. Being able to access these external
files fully helps our algorithms detect your site's responsive web design configuration and treat
it appropriately. You can use the
[Fetch and render as Google](https://support.google.com/webmasters/answer/158587)
feature in Webmaster Tools to test how our indexing algorithms see your site.


As always, if you need more help you can ask a question in
[our webmaster forum](https://support.google.com/webmasters/threads?hl=en&thread_filter=(category:crawling_indexing_ranking)).


Posted by Keita Oda, Software Engineer, and
[Pierre Far](https://developers.google.com/search/blog/authors/pierre-far),
Webmaster Trends Analyst