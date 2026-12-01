<!-- source: https://web.dev/blog/inp-cwv-march-12 -->
Interaction to Next Paint will officially become a Core Web Vital and will replace First Input Delay on March 12.


![Jeremy Wagner](https://web.dev/images/authors/jlwagner-v7.jpg) Jeremy Wagner [GitHub](https://github.com/malchata) [LinkedIn](https://www.linkedin.com/in/malchata) [Homepage](https://jlwagner.net/) ![Rick Viscomi](https://web.dev/images/authors/rviscomi.jpg) Rick Viscomi [GitHub](https://github.com/rviscomi) [Bluesky](https://bsky.app/profile/rviscomi.dev) [Homepage](https://web.dev/rviscomi.dev/)

<br />

> [!NOTE]
> **Note:** Interaction to Next Paint (INP) is now a [stable](https://web.dev/articles/vitals.md.txt#stable) Core Web Vital metric, and has officially replaced [First Input Delay (FID)](https://web.dev/articles/fid.md.txt).

The [Web Vitals program](https://web.dev/articles/vitals.md.txt) provides metrics to help web developers measure key aspects of the user experience on the web. [First Input Delay (FID)](https://web.dev/articles/fid.md.txt) represented the responsiveness aspect of the program, but over time, it became clear that a new metric was needed to capture aspects of interactivity on the web that FID did not. The Chrome team recognized this need, and introduced [Interaction to Next Paint (INP)](https://web.dev/articles/inp.md.txt) as an [experimental metric](https://web.dev/articles/vitals.md.txt#experimental) in May 2022. Last year, INP became a [pending metric](https://web.dev/articles/vitals.md.txt#pending), and [we announced](https://web.dev/blog/inp-cwv.md.txt) that INP would be promoted to [stable status](https://web.dev/articles/vitals.md.txt#lifecycle) in March 2024.

Today, we're announcing that **INP will officially become a Core Web Vital and replace FID on March 12 of this year** , and that **FID will be deprecated** in this transition.
![A diagram showing INP's progress in the Web Vitals program in three phases. Beginning in May 2022, INP was introduced by Chrome as an experimental metric. In May 2023, it was announced that INP would become a Core Web Vital in March 2024. Yet to occur is INP's formal introduction as a Core Web Vital on March 12, 2024, replacing FID.](https://web.dev/static/blog/inp-cwv-march-12/image/fig-1.svg) Interaction to Next Paint (INP) promotion timeline.

This post offers advice from the Chrome Team for how to prepare for this change, and what to expect once the changes take effect.

## How can I prepare?

The first step in this transition is to figure out [if your website's INP passes the "good" threshold](https://web.dev/articles/inp.md.txt#what_is_a_good_inp_score). All Core Web Vitals are scored based on how well they perform in [the field](https://web.dev/articles/lab-and-field-data-differences.md.txt#field-data) at the 75th percentile of all page loads.

The easiest way to see how your website is doing on INP is to use [PageSpeed Insights](https://pagespeed.web.dev/), which surfaces data from the [Chrome User Experience Report (CrUX)](https://developer.chrome.com/docs/crux). CrUX is the official dataset of the Web Vitals program, and may be a potential source of field data for your website.

Another source of field data may come from a [Real User Monitoring (RUM)](https://en.wikipedia.org/wiki/Real_user_monitoring) provider, which also observes your website's performance in the field. If you're working with a RUM provider, ask about their INP support.

> [!IMPORTANT]
> **Important:** In order for your website to be included in CrUX, it must meet [certain eligibility criteria](https://developer.chrome.com/docs/crux/methodology#eligibility). Additionally, if you already work with a RUM provider to collect field data, [you may notice differences](https://web.dev/articles/crux-and-rum-differences.md.txt) between what you see in CrUX versus what your RUM provider is telling you.

If you find that your website's INP is either in the "needs improvement" or "poor" category, we've prepared several resources to help you improve it, beginning with how to diagnose and troubleshoot INP:

- [Find slow interactions in the field](https://web.dev/articles/find-slow-interactions-in-the-field.md.txt).
- [Manually diagnose slow interactions in the lab](https://web.dev/articles/manually-diagnose-slow-interactions-in-the-lab.md.txt).

Once you know what the problem is, you can use the following guides to figure out which parts of the interaction you should optimize for:

- [Optimize long tasks](https://web.dev/articles/optimize-long-tasks.md.txt) if you have JavaScript that's taking up considerable time on the main thread. If you're experiencing a lot of main thread activity during page load that's kicking off a lot of long tasks on the main thread, you might be experiencing problems with [excessive script evaluation tasks](https://web.dev/articles/script-evaluation-and-long-tasks.md.txt).
- [Optimize input delay](https://web.dev/articles/optimize-input-delay.md.txt) if it's taking a long time for interactions to begin processing.
- Large DOMs can require a lot of rendering work, and interactions often change the DOM. It's best to [avoid large, complex layouts and layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing.md.txt), and [minimize DOM size](https://web.dev/articles/dom-size-and-interactivity.md.txt) where you can.
- [If you have complex CSS selectors](https://web.dev/articles/reduce-the-scope-and-complexity-of-style-calculations.md.txt), they too can cause considerable work in response to user interactions.
- Finally, if your website renders much of its HTML on the client through JavaScript, it's important to know how [client-side rendering of HTML can affect interactivity](https://web.dev/articles/client-side-rendering-of-html-and-interactivity.md.txt).

INP's complexity means that you'll be optimizing for interactivity in many ways---but it's worth the effort. There have been several case studies done---such as those from [The Economic Times](https://web.dev/case-studies/economic-times-inp.md.txt) and [redBus](https://web.dev/case-studies/redbus-inp.md.txt)---on how reducing interaction latency improves business outcomes. Optimizing INP on your site may help you to achieve your goals as well.

## What will happen once INP becomes a Core Web Vital?

It's worth repeating that **INP will officially become a Core Web Vital and replace FID on March 12 of this year** . Another outcome of this is that **FID will no longer be a Core Web Vital, and will be officially deprecated and removed from the program**.

As a result, you can expect to see changes in FID documentation. Historically important documentation about FID will remain in place, but prominent notices will be added to stress FID's deprecated status, and to refer to INP documentation. Other FID-centric documentation may be removed altogether and redirected to relevant INP documentation.

FID is still represented in many of Google's tools, but so is INP. FID will be removed from Google Search Console as soon as INP becomes a Core Web Vital on March 12. All other tools---such as PageSpeed Insights and CrUX---will offer a six-month deprecation period to give developers a chance to update their code.

Finally, if you have any questions about what INP's inclusion in Core Web Vitals means for Google Search, refer to the [INP announcement post on Google Search Central](https://developers.google.com/search/blog/2023/05/introducing-inp).

## The road ahead

INP's inclusion in Core Web Vitals has been carefully planned over the last two years, and it represents a significant step forward. We believe that INP's holistic approach to responsiveness on the web will help developers to better assess and improve this important aspect of the user experience, and lead to a more responsive web over time. With INP set to become a Core Web Vital on March 12, we hope developers take this time to understand and optimize their INP performance.

As always, if you have questions or concerns, we welcome your feedback at [web-vitals-feedback@googlegroups.com](https://groups.google.com/g/web-vitals-feedback/) when it comes to INP, FID, or any other metrics in the Web Vitals program.