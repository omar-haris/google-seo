<!-- source: https://developers.google.com/search/blog/2008/10/webmaster-tools-shows-crawl-error -->
# Webmaster Tools shows Crawl error sources

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). Read more about what's new in [Search Console](https://developers.google.com/search/blog/2018/01/introducing-new-search-console), which replaced Webmaster Tools.

Monday, October 13, 2008


Ever since we released the [crawl errors](https://developers.google.com/search/blog/2006/08/more-webmaster-tools)
feature in
[Webmaster Tools](https://search.google.com/search-console),
webmasters have asked for the sources of the URLs causing the errors. Well, we're listening! We
know it was difficult for those of you who wanted to identify the cause of a particular "Not
found" error, in order to prevent it in the future or even to request a correction, without
knowing the source URL. Now, Crawl error sources makes the process of tracking down the causes
of "Not found" errors a piece of cake. This helps you improve the user experience on your site
and gives you a jump start for
[links week](https://developers.google.com/search/blog/2008/10/links-information-straight-from-source)
(check out our updated post on
"[Good times with inbound links](https://developers.google.com/search/blog/2008/10/good-times-with-inbound-links)"
to get the scoop).


In our "Not Found" and "Errors for URLs in Sitemaps" reports, we've added the "Linked From"
column. For every error in these reports, the "Linked From" column now lists the number of pages
that link to a specific "Not found" URL.
![the linked from column in the 404 webmaster tools report shows the number of pages that link to a specific broken url](https://developers.google.com/static/search/blog/images/import/056e97a62ccf20ae61d19ec951565e97.png)


Clicking on an item in the "Linked From" column opens a separate dialog box which lists each page
that linked to this URL along with the date it was discovered. The source URL for the
`404` can be within or external to your site.
![](https://developers.google.com/static/search/blog/images/import/ad3700794d209fa1c33e1dfac96b6533.png) ![](https://developers.google.com/static/search/blog/images/import/6d2a57c532634d424da2e2d46d5b5223.png)


For those of you who just want the data, we've also added the ability to download all your crawl
error sources at once. Just click the "Download all sources of errors on this site" link to
download all your site's crawl error sources.
![](https://developers.google.com/static/search/blog/images/import/524b9ce46a2b51e0723c5165cb3c4863.png)


Again, if we report crawl errors for your website, you can use crawl error sources to quickly
determine if the cause is from your site or someone else's. You'll have the information you need
to contact them to get it fixed, and if needed, you can still put in place
[redirects on your own site to the appropriate URL](https://developers.google.com/search/blog/2008/08/now-that-weve-bid-farewell-to-soft-404s).
Just sign in to
[Webmaster Tools](https://search.google.com/search-console)
and check it out for your verified site. You can help people visiting your site---from anywhere on
the web---find what they're looking for.


Written by [Jonathan Simon](https://developers.google.com/search/blog/authors/jonathan-simon), Webmaster Trends Analyst and Michael Williamson, Webmaster Tools Intern