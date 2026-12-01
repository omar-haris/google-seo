<!-- source: https://developers.google.com/search/blog/2005/08/whats-in-name -->
August 25, 2005

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). For up-to-date information, check our [sitemaps
> documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

How should you name your Sitemap? What extension should you give it?


The short answer is that you can name your Sitemap anything you want. You can use any extension.
Just submit the URL to us, and we'll go pick it up.


The better answer is a little longer. We recommend that you give your Sitemap an extension that
identifies the file type. For instance, if you create
[a simple text file](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview.md.txt#text_file)
that lists URLs, we suggest giving that Sitemap a `.txt` extension.


If you create an XML Sitemap that uses our
[Sitemap protocol](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview.md.txt),
give it an `.xml` extension. If you compress that file using gzip, give it an
`.xml.gz` extension.


If you use our [Sitemap Generator](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview.md.txt)
to create a Sitemap, you specify the resulting Sitemap name in the `config.xml` file.
The default name is `sitemap.xml.gz`. If you keep the `.gz` extension, the
resulting Sitemap file will be compressed. If you change this name to have an `.xml`
extension, the resulting file will not be compressed. We suggest you compress the file so that
your webserver will take less of a bandwidth used when we download it.


You can submit the URL of a script that dynamically generates an XML Sitemap when we download it.
That script might have an extension such as `.asp` or `.php` (depending on
the script type). The extension of the file isn't a problem, but if your script takes a long time
to run, the delay will look like a server timeout and we'll try again later. If you have trouble
getting this type of Sitemap submitted, make sure your script is responsive. Also ensure that your
webserver doesn't automatically add things (such as HTML headers and footers) to the generated
files, since that would cause the resulting XML file to have parsing errors.


One more thing about naming. You can name your Sitemap anything you want... almost. You can't name
it robots.txt. And if you use a
[robots.txt file](https://developers.google.com/search/docs/crawling-indexing/robots/intro.md.txt) for your site, make sure
that it doesn't restrict our access to your Sitemap file.

Posted by [Vanessa Fox](https://www.vanessafox.com/)