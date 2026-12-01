<!-- source: https://developers.google.com/search/blog/2010/08/google-now-indexes-svg -->
# Google now indexes SVG

Wednesday, September 01, 2010


You can now use Google search to find SVG documents.
[SVG](https://www.w3.org/Graphics/SVG/)
is an open, XML-based format for vector graphics with support for interactive elements. We're big
fans of open standards, and our mission is to organize the world's information, so indexing SVG
is a natural step.


We index SVG content whether it is in a standalone file or embedded directly in HTML. The web is
big, so it may take some time before we crawl and index most SVG files, but as of today you may
start seeing them in your search results. If you want to see it yourself, try searching for
[sitemap site:fastsvg.com](https://www.google.com/search?q=sitemap+site:fastsvg.com)
or
[HideShow site:svg-whiz.com](https://www.google.com/search?q=HideShow+site:svg-whiz.com).


If you host SVG files and you wish to exclude them from Google's search results, you can use the
[`X-Robots-Tag: noindex` rule in the HTTP header](https://googleblog.blogspot.com/2007/07/robots-exclusion-protocol-now-with-even.html).


Check out Webmaster Central for a full list of
[file types we support](https://developers.google.com/search/docs/crawling-indexing/indexable-file-types).

Posted by Bogdan Stanescu and John Sarapata, Software Engineers