<!-- source: https://developers.google.com/search/blog/2010/06/crawl-errors-now-reports-soft-404s -->
Monday, June 07, 2010


Today we're releasing a feature to help you discover if your site serves undesirable
`soft` or `crypto` `404`s. A `soft 404` occurs
when a webserver responds with a `200 OK`
[HTTP response code](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes)
for a page that doesn't exist rather than the appropriate `404 Not Found`.
`Soft 404`s can limit a site's crawl coverage by search engines because these duplicate
URLs may be crawled instead of pages with unique content.


The web is infinite, but the time search engines spend crawling your site is limited. Properly
reporting non-existent pages with a `404` or `410` response code can improve
the crawl coverage of your site's best content. Additionally, `soft 404`s can
potentially be confusing for your site's visitors as described in our past blog post,
[Farewell to `soft 404` pages](https://developers.google.com/search/blog/2008/08/farewell-to-soft-404s.md.txt).


You can find the new `soft 404` reporting feature under the Crawl errors section in
[Webmaster Tools](https://search.google.com/search-console).
![soft 404 errors in the crawl error feature in webmaster tools](https://developers.google.com/static/search/blog/images/import/19c645520ae91827ff095e50ae170637.png)


Here's a list of steps to correct `soft 404` errors to help both Google and your users:

1. Check whether you have `soft 404` errors listed in Webmaster Tools
2. For the `soft 404` errors, determine whether the URL:
   1. Contains the correct content and properly returns a `200` response (not actually a `soft 404`)
   2. Should `301` redirect to a more accurate URL
   3. Doesn't exist and should return a `404` or `410` response
3. Confirm that you've configured the proper HTTP Response by using [Fetch as Googlebot](https://developers.google.com/search/blog/2009/10/fetch-as-googlebot-and-malware-details.md.txt) in Webmaster Tools
4. If you now return `404` errors, you may want to customize your `404` page to aid your users. Our [custom `404` widget](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors.md.txt#pagegone) can help.


We hope that you're now better enabled to find and correct `soft 404` errors on your
site. If you have feedback or questions about the new `soft 404` error reporting
feature or any other Webmaster Tools feature, please share your thoughts with us in the
[Webmaster Help Forum](https://support.google.com/webmasters/community).


Written by
[Jonathan Simon](https://developers.google.com/search/blog/authors/jonathan-simon.md.txt),
Webmaster Trends Analyst