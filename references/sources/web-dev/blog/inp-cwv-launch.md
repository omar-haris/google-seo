<!-- source: https://web.dev/blog/inp-cwv-launch -->
Interaction to Next Paint is now a stable Core Web Vital metric, replacing First Input Delay.


![Rick Viscomi](https://web.dev/images/authors/rviscomi.jpg) Rick Viscomi [GitHub](https://github.com/rviscomi) [Bluesky](https://bsky.app/profile/rviscomi.dev) [Homepage](https://web.dev/rviscomi.dev/)

<br />

Today's the day! After years of work, we're finally ready to make [Interaction to Next Paint (INP)](https://web.dev/articles/inp.md.txt) a stable Core Web Vital metric. This marks a significant step forward in the way we measure interaction responsiveness, addressing many of the shortcomings of [First Input Delay (FID)](https://web.dev/articles/fid.md.txt).
![A diagram showing INP's progress in the Web Vitals program in three phases. Beginning in May 2022, INP was introduced by Chrome as an experimental metric. In May 2023, it was announced that INP would become a Core Web Vital in March 2024. Now, we're formally introducing INP as a Core Web Vital, replacing FID.](https://web.dev/static/blog/inp-cwv-launch/image/inp-launch.svg) Interaction to Next Paint (INP) promotion timeline.

In this post, we'll quickly recap what exactly is changing today, set a more specific timeline for deprecating and removing FID from Chrome tools, and share some resources to help you find and fix INP issues.

## What's changing today

On the Chrome side, all of our Core Web Vitals tools will now reflect INP's stable status wherever applicable. For example, tools like PageSpeed Insights, the CrUX Dashboard, and the Web Vitals extension will more prominently show INP in the trio of Core Web Vitals metrics. In PageSpeed Insights specifically, the Core Web Vitals assessment logic will evaluate INP performance instead of FID. To learn more about the corresponding changes to Search Console, refer to the Search team's [blog post](https://developers.google.com/search/blog/2023/05/introducing-inp#what-this-means-for-google-search-console).

Additionally, starting today some tools may display a deprecation notice for FID as a warning that the metric is no longer a Core Web Vital and it will be removed. The following [FID deprecation timeline](https://web.dev/blog/inp-cwv-launch.md.txt#fid_deprecation_timeline) section discusses the dates to know to ensure that you're fully transitioned off of FID.

## FID deprecation timeline

Now that INP has replaced FID as a Core Web Vital metric, Chrome is officially deprecating support for FID. What this means is that Chrome tools will no longer guarantee FID availability and developers will have until **September 9, 2024** to transition over to INP.

This is especially important for consumers of the [Chrome User Experience Report (CrUX)](https://developer.chrome.com/docs/crux/api) or [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/get-started) APIs. Applications that process FID data from either of these APIs must be transitioned over to INP by September 9 to avoid any breakages or disruptions in service. To be clear, this will be a breaking change in the latest versions of the APIs, and there *will not* be a bump in the major version numbers!

## Resources to optimize INP

Regardless of whether you're looking at INP for the first time or you're a responsiveness pro, the [collection of INP optimization resources](https://web.dev/explore/how-to-optimize-inp) is a great starting point to find what you're looking for. This evergreen collection of docs covers everything from the definition of the metric itself, techniques to measure it locally and with real-users, practical advice to optimize a variety of use cases, and a list of real-world case studies showing the guidance in action.

Using these docs, here's a general workflow you can follow to find and fix INP issues on your site:

1. Familiarize yourself with how INP measures responsiveness to user interactions in the [canonical INP docs](https://web.dev/articles/inp.md.txt).

2. Look at real-user data to assess your site's INP performance. At least 75% of INP experiences should respond to user input in under 200 milliseconds to be considered good. If your site already has good INP, don't sweat it!

   - Plug your URL into [PageSpeed Insights](https://pagespeed.web.dev/) or check out the [Core Web Vitals report](https://support.google.com/webmasters/answer/9205520) on Search Console, if your website is included in the [CrUX dataset](https://developer.chrome.com/docs/crux/methodology#eligibility).

   - Check with your analytics provider if they support INP monitoring.

   - Roll your own INP solution [using web-vitals.js](https://developers.google.com/codelabs/chrome-web-vitals-js).

3. If needed, instrument your site to [collect diagnostic information](https://web.dev/articles/find-slow-interactions-in-the-field.md.txt) about the user experiences. This is important metadata such as which page element the user interacted with and why it was slow, as well as other useful data. In aggregate, this information will help you understand the biggest opportunities for improvement.

4. [Reproduce the slow interactions locally](https://web.dev/articles/manually-diagnose-slow-interactions-in-the-lab.md.txt) with Chrome DevTools. This will help you see exactly what's happening under the hood and what the offending code is.

5. [Optimize your code](https://web.dev/articles/optimize-inp.md.txt) to do as little work as possible while handling a user interaction:

   - [Avoid or break up long-running blocks of JavaScript](https://web.dev/blog/top-cwv-2023#avoid_or_break_up_long_tasks).

   - [Avoid unnecessary JavaScript](https://web.dev/blog/top-cwv-2023#avoid_unnecessary_javascript).

   - [Avoid large rendering updates](https://web.dev/blog/top-cwv-2023#avoid_large_rendering_updates).

6. Measure your changes locally and monitor your real-user experiences to ensure that your INP performance is getting (and staying!) fast.

Hopefully, this guidance puts you on the right path to optimizing INP. If you encounter any issues along the way, you can always get help by posting a question tagged with [`interaction-to-next-paint`](https://stackoverflow.com/questions/tagged/interaction-to-next-paint) on Stack Overflow.

Launching INP as a Core Web Vital has been a long time coming, looking back to our first post about building [a better responsiveness metric](https://web.dev/blog/better-responsiveness-metric.md.txt) in 2021. Since then, we've taken all of the amazing [community feedback](https://groups.google.com/g/web-vitals-feedback) into consideration, and developed a metric that we firmly believe will guide developers towards improving an underserved area of user experiences, ultimately leading to a better web. Thank you all for your help in shaping this metric, and all of your hard work to improve the state of responsiveness!