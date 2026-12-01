<!-- source: https://developers.google.com/search/blog/2006/04/using-lastmod-attribute -->
# Using the lastmod attribute

April 14, 2006


With our
[recent infrastructure changes](https://developers.google.com/search/blog/2006/03/improving-things-behind-scenes),
we've made some minor changes in how we process the
[lastmod attribute](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines).
If you omit the time portion, it defaults to midnight UTC (00:00:00Z). If you specify a time, but
omit the timezone, you'll get an invalid date error. You'll also get an invalid date error if you
specify an invalid date or time (like February 80th) or the date isn't in the correct format.
You'll no longer see errors associated with future dates.


Dates must use
[W3C Datetime encoding](https://www.w3.org/TR/NOTE-datetime),
although you can omit the time portion. For instance, the following are both valid:

- 2005-02-21
- 2005-02-21T18:00:15+00:00

Posted by [Vanessa Fox](https://www.vanessafox.com/)