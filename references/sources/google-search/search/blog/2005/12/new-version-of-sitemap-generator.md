<!-- source: https://developers.google.com/search/blog/2005/12/new-version-of-sitemap-generator -->
# New version of Sitemap Generator

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

December 07, 2005


We recently
[uploaded a new version](https://sourceforge.net/project/showfiles.php?group_id=137793&package_id=153422)
(v1.4) of the
[Sitemap Generator](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview) tool.


This version has the same features as the last one, but fixes a subtle bug in writing GZip
compressed Sitemap files. The old version stored more path information than it needed to when it
created GZip files, and this was a point of concern for some webmasters.


The bug was found, and the bugfix suggested, by members of the
[Sitemaps community](https://support.google.com/webmasters/community).
Thanks for bringing it to our attention.

Posted by [Vanessa Fox](https://www.vanessafox.com/)