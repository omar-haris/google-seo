<!-- source: https://developers.google.com/search/blog/2009/08/help-test-some-next-generation -->
# Help test some next-generation infrastructure

Monday, August 10, 2009

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).

To build a great web search engine, you need to:

1. Crawl a large chunk of the web.
2. Index the resulting pages and compute how reputable those pages are.
3. Rank and return the most relevant pages for users' queries as quickly as possible.


For the last several months, a large team of Googlers has been working on a secret project: a
next-generation architecture for Google's web search. It's the first step in a process that will
let us push the envelope on size, indexing speed, accuracy, comprehensiveness and other
dimensions. The new infrastructure sits "under the hood" of Google's search engine, which means
that most users won't notice a difference in search results. But web developers and power
searchers might notice a few differences, so we're opening up a web developer preview to collect
feedback.


Some parts of this system aren't completely finished yet, so we'd welcome feedback on any issues
you see. We invite you to visit the web developer preview of Google's new infrastructure at
<https://www2.sandbox.google.com/>
and try searches there.


Right now, we only want feedback on the **differences** between Google's current search results
and our new system. We're also interested in higher-level feedback ("These types of sites seem to
rank better or worse in the new system") in addition to "This specific site should or shouldn't
rank for this query." Engineers will be reading the feedback, but we won't have the cycles to
send replies.


Here's how to give us feedback: Do a search at
<https://www2.sandbox.google.com/>
and look on the search results page for a link at the bottom of the page that says "Dissatisfied?
Help us improve." Click on that link, type your feedback in the text box and then include the word
**caffeine** somewhere in the text box. Thanks in advance for your feedback!

> [!NOTE]
> **Update on August 11, 2009:** If you have language or country specific feedback on our new system's search results, we're happy to hear from you. It's a little more difficult to obtain these results from the [sandbox URL](https://www2.sandbox.google.com/), though, because you'll need manually alter the [query parameters](https://www.google.com/coop/docs/cse/resultsxml.html#WebSearch_Query_Parameter_Definitions).

You can change these two values appropriately:

```
hl=language
```

```
gl=country_code
```

Examples:


German language in Germany: `&hl=de&gl=de`


[https://www2.sandbox.google.com/search?hl=de\&gl=de\&q=alle+meine+entchen](https://www2.sandbox.google.com/search?hl=de&gl=de&q=alle+meine+entchen)


Spanish language in Mexico: `&hl=es&gl=mx`


[https://www2.sandbox.google.com/search?hl=es\&gl=mx\&q=de+colores](https://www2.sandbox.google.com/search?hl=es&gl=mx&q=de+colores)


And please don't forget to add the word "caffeine" in the feedback text box.
:)


Posted by Sitaram Iyer, Staff Software Engineer, and [Matt Cutts](https://www.mattcutts.com/blog/), Principal Engineer