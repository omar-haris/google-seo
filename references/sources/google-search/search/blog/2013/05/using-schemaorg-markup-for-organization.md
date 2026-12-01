<!-- source: https://developers.google.com/search/blog/2013/05/using-schemaorg-markup-for-organization -->
# Using schema.org markup for organization logos

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore). Check out our documentation about [logo markup](https://developers.google.com/search/docs/appearance/structured-data/organization#logo).

Wednesday, May 15, 2013


Today, we're launching support for the schema.org markup for organization logos, a way to connect
your site with an iconic image. We want you to be able to specify which image we use as your logo
in Google search results.


Using schema.org
[`Organization` markup](https://schema.org/Organization),
you can indicate to our algorithms the location of your preferred logo. For example, a business
whose home page is www.example.com can add the following markup using visible on-page elements on
their home page:

```
<div itemscope itemtype="https://schema.org/Organization">
  <a itemprop="url" href="https://www.example.com/">Home</a>
  <img itemprop="logo" src="https://www.example.com/logo.png" />
</div>
```

> [!NOTE]
>
> **Update 21 October 2014**: You can also use any other supported syntax such as this JSON-LD
> code:
>
> ```
> <script type="application/ld+json">
>       {
>       "@context": "https://schema.org/",
>       "@type": "Organization",
>       "url": "https://www.example.com/",
>       "logo": "https://www.example.com/logo.png"
>       }
>     </script>
> ```


This example indicates to Google that this image is designated as the organization's logo image
for the home page also included in the markup, and, where possible, may be used in Google search
results. Markup like this is a strong signal to our algorithms to show this image in preference
over others, for example when we show Knowledge Graph on the right hand side based on users'
queries.


As always, please ask us in the
[Webmaster Help Forum](https://support.google.com/webmasters/threads?hl=en&thread_filter=(category:structured_data))
if you have any questions.


Posted by [RJ Ryan](https://plus.google.com/117143425882245613158/?rel=author),
Google Engineer