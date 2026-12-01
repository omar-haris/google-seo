<!-- source: https://developers.google.com/search/blog/2012/07/introducing-structured-data-dashboard -->
# Introducing the Structured Data Dashboard

Wednesday, August 01, 2012

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). To monitor structured data, use the [Rich result status reports](https://support.google.com/webmasters/answer/7552505) in Search Console.


Structured data is becoming an increasingly important part of the web ecosystem. Google makes use
of structured data in a number of ways including
[rich snippets](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
which allow websites to highlight specific types of content in search results. Websites
participate by marking up their content using industry-standard formats and schemas.


To provide webmasters with greater visibility into the structured data that Google knows about for
their website, we're introducing today a new feature in Webmaster Tools - the Structured Data
Dashboard. The Structured Data Dashboard has three views: site, item type and page-level.

## Site-level view


At the top level, the Structured Data Dashboard, which is under Optimization, aggregates this data
(by root item type and vocabulary schema). Root item type means an item that is not an attribute
of another on the same page. For example, the site below has about 2 million Schema.Org
annotations for `Books`
("<https://schema.org/Book>").
![the Structured Data Dashboard in Webmaster Tools](https://developers.google.com/static/search/blog/images/import/aa1596c06b185056e37e21efa116987d.png)

## Itemtype-level view

It also provides per-page details for each item type, as seen below:
![Structured data Itemtype-level view in webmaster tools](https://developers.google.com/static/search/blog/images/import/1cb514fb89eeb37e53c5c9276388a98f.png)


Google parses and stores a fixed number of pages for each site and item type. They are stored in
decreasing order by the time in which they were crawled. We also keep all their structured data
markup. For certain
[item types](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
we also provide specialized preview columns as seen in this example below (for example,
`Name` is specific to schema.org
[`Product`](https://schema.org/Product)).
![Structured data Itemtype-level view in webmaster tools for product annotations](https://developers.google.com/static/search/blog/images/import/82014d85ce0726587d29346f2de77b97.png)


The default sort order is such that it would facilitate inspection of the most recently added Structured Data.

## Page-level view


Last but not least, we have a details page showing all attributes of every item type on the given
page (as well as a link to the
[Rich Snippet testing tool](https://www.google.com/webmasters/tools/richsnippets)
for the page in question).
![Structured data page level view in webmaster tools](https://developers.google.com/static/search/blog/images/import/c4588731005b1bd83372c0ad55c626bd.png)


Webmasters can use the Structured Data Dashboard to verify that Google is picking up new markup,
as well as to detect problems with existing markup, for example monitor potential changes in
instance counts during site redesigns.

Posted by Thomas Biggs and [Andrei Pascovici](https://developers.google.com/search/blog/authors/andrei-pascovici), Webmaster Tools Team