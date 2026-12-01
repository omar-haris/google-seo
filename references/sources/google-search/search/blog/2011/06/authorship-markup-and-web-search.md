<!-- source: https://developers.google.com/search/blog/2011/06/authorship-markup-and-web-search -->
# Authorship markup and web search

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

Tuesday, June 07, 2011


Today we're beginning to support authorship markup---a way to connect authors with their content on
the web. We're experimenting with using this data to help people find content from great authors
in our search results.


We now support markup that enables websites to publicly link within their site from content to
author pages. For example, if an author at The New York Times has written dozens of articles,
using this markup, the webmaster can connect these articles with a New York Times author page.
An author page describes and identifies the author, and can include things like the author's bio,
photo, articles and other links.


If you run a website with authored content, you'll want to learn about authorship markup in our
[Help Center](https://www.google.com/support/webmasters/bin/answer.py?answer=1229920).
The markup uses existing standards such as HTML5 (`rel="author"`) and XFN
(`rel="me"`) to enable search engines and other web services to identify works by the
same author across the web. If you're already doing structured data markup using
[microdata from schema.org](https://developers.google.com/search/blog/2011/06/introducing-schemaorg-search-engines),
we'll interpret that authorship information as well.


We wanted to make sure the markup was as easy to implement as possible. To that end, we've already
worked with several sites to markup their pages, including The New York Times, The
Washington Post, CNET, Entertainment Weekly, The New Yorker and others. In addition, we've taken
the extra step to add this markup to everything hosted by YouTube and Blogger. In the future,
both platforms will automatically include this markup when you publish content.


We know that great content comes from great authors, and we're looking closely at ways this markup
could help us highlight authors and rank search results.


Posted by
[Othar Hansson](https://plus.google.com/107899204703103704505/about),
Software Engineer