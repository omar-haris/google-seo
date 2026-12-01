<!-- source: https://developer.chrome.com/docs/lighthouse/pwa/pwa-page-transitions -->
> [!CAUTION]
> **Caution:** PWA testing in Lighthouse is deprecated. For more information on its deprecation see [Chrome's updated Installability Criteria](https://developer.chrome.com/blog/update-install-criteria.md.txt). For guidance on testing, refer to the [PWA documentation.](https://developer.chrome.com/docs/devtools/progressive-web-apps.md.txt)

Quick page transitions are key to how users perceive the performance of your
[Progressive Web App (PWA)](https://web.dev/explore/progressive-web-apps#make-it-installable).
Transitions should feel snappy, even on a slow network.

## Recommendations

To find slow page transitions,
navigate your web app using a simulated slow network. To do that in Chrome:

\[comment\]: \<\> (The first two list items arefr om a shortcode from web.dev, but it was not translated from English for any language.)
1. Press `<kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>J</kbd>` (or `<kbd>Command</kbd>+<kbd>Option</kbd>+<kbd>J</kbd>` on Mac) to open DevTools.
2. Click the **Network** tab.
3. In the **Throttling** drop-down list, select **Slow 3G**.

Every time you tap a link or button in the app,
check that the page responds immediately in one of two ways:

- The page transitions immediately to the next screen and shows a loading screen while waiting for content from the network.
- The page shows a loading indicator while the app waits for a response from the network.

If you're working on a client-rendered single-page app,
transition the user to the next page immediately and show a
[skeleton screen](http://hannahatkin.com/skeleton-screens/).
Make sure to immediately show any content that's already available,
such as the page title or thumbnail,
while the rest of the content loads.

> [!NOTE]
> **Note:** In the Lighthouse report UI the full PWA badge is given when you pass all of the audits in all of the PWA subcategories (**Fast and reliable** , **Installable** , and **PWA optimized**).

## Resources

- [Source code for **Page transitions don't feel like they block on the network** audit](https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/manual/pwa-page-transitions.js)
- [Skeleton Screen](http://hannahatkin.com/skeleton-screens/)