<!-- source: https://developers.google.com/search/blog/2009/10/using-rssatom-feeds-to-discover-new -->
# Using RSS/Atom feeds to discover new URLs

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

Friday, October 30, 2009


Google uses numerous sources to find new webpages, from links we find on the web to
[submitted URLs](https://www.google.com/addurl/). We aim to
discover new pages quickly so that users can find new content in Google search results soon after
they go live. We recently launched a feature that uses RSS and Atom feeds for the discovery of
new webpages.


RSS/Atom feeds have been very popular in recent years as a mechanism for content publication.
They allow readers to check for new content from publishers. Using feeds for discovery allows us
to get these new pages into our index more quickly than traditional crawling methods. We may use
many potential sources to access updates from feeds including Reader, notification services, or
direct crawls of feeds. Going forward, we might also explore mechanisms such as
[PubSubHubbub](https://code.google.com/p/pubsubhubbub/)
to identify updated items.


In order for us to use your RSS/Atom feeds for discovery, it's important that crawling these files
is not disallowed by your [robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro).
To find out if Googlebot can crawl your feeds and find your pages as fast as possible, test your
feed URLs with the
[robots.txt tester in Google Webmaster Tools](https://support.google.com/webmasters/answer/6062598).


Written by Raymond Lo, Guhan Viswanathan, and Dave Weissman, Crawl and Indexing Team