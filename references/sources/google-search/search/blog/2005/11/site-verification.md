<!-- source: https://developers.google.com/search/blog/2005/11/site-verification -->
November 18, 2005

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). For up-to-date information, check our [site verification documentation](https://support.google.com/webmasters/answer/9008080).


This morning we learned of an issue with the Google Sitemaps tool that may have temporarily
enabled users to view statistics about sites they do not own. We acted quickly and fixed the
issue. To ensure the security of all sites using the Google Sitemaps tool, we will re-verify all
sites added in the last 48 hours.


When we
[first started showing statistics](https://developers.google.com/search/blog/2005/08/mobile-pages-and-new-statistics.md.txt)
a couple of months ago, we put a system in place to prevent anyone other than site owners from
seeing stats for a site. We ask each site owner to place a unique file on the site and then we
check to see if that file exists. When we do that check, we first make sure that the server isn't
misconfigured to return a valid page when a request is made for a page that doesn't exist. We only
verify sites that are configured correctly. You can read more about that process in our
[documentation](https://support.google.com/webmasters/answer/9008080#verificationfileconfigerror).


Unfortunately, with our latest release, a bug prevented this process from working correctly. We
fixed this as soon as we found out about the problem. We take your privacy very seriously and are
currently investigating other approaches to further enhance security.

Posted by [Vanessa Fox](https://www.vanessafox.com/)