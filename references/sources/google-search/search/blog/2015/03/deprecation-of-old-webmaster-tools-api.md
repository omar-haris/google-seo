<!-- source: https://developers.google.com/search/blog/2015/03/deprecation-of-old-webmaster-tools-api -->
# Deprecation of the old Webmaster Tools API

Thursday, March 12, 2015


Last fall we announced the
[new Webmaster Tools API](https://developers.google.com/search/blog/2014/09/an-update-to-webmaster-tools-api), which
helps you to automate a number of important aspects using code. With the
[pending shutdown of `ClientLogin`](https://googledevelopers.blogspot.com/2015/02/reminder-clientlogin-shutdown-scheduled.html),
we're going to turn down the
[old Webmaster Tools API](https://developers.google.com/search/blog/2008/06/get-cooking-with-webmaster-tools-api) on
April 20, 2015.


If you're still using the old API, getting started with the new one is fairly easy. The new API
covers everything from the old version except for messages and keywords. We have examples in
[Python](https://developers.google.com/webmaster-tools/v3/quickstart/quickstart-python),
[Java](https://developers.google.com/webmaster-tools/v3/quickstart/quickstart-java), as well as
[OACurl](https://developers.google.com/webmaster-tools/v3/quickstart/quickstart-oacurl)
(for command-line fans and quick testing). Additionally, there's the
[Site Verification API](https://developers.google.com/site-verification)
to add sites programmatically to your account. The
[Python search query data download](https://developers.google.com/search/blog/2011/12/download-search-queries-data-using)
will continue to be available for the moment, and replaced by an API in the upcoming quarters.


As always, should you have any questions, you can post in our
[Webmaster Help Forum](https://support.google.com/webmasters/go/community).


Posted by [John Mueller](https://twitter.com/johnmu?rel=next),
fan of command lines and APIs, Google Zuerich