<!-- source: https://developers.google.com/search/blog/2005/11/changing-domains -->
November 11, 2005

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). For up-to-date information, check our [site move
> documentation](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).


From our
[Google Group](https://support.google.com/webmasters/community):


**I've moved my site to a new domain. Can I submit a Sitemap to tell you to index the new
site rather than the old site?**


Submitting a Sitemap for the new site is a great first step, because that helps us learn about
the new pages right away. Make sure you place the new Sitemap in the root directory of the new
site as the Sitemap must be located on the same domain as the site URLs contained in it.


Another important thing to do is redirect visitors from the old site to the new one. Put a
`301` (permanent) redirect on every page of the old site to point to the corresponding
page on the new site.


You can find out more about `301` HTTP redirects from
[RFC-2616](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html#sec10.3.2)
and you can learn more about how to make the site move a smooth one from our
[Google Help Center](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes.md.txt).

Posted by [Vanessa Fox](https://www.vanessafox.com/)