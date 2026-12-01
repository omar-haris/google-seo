<!-- source: https://developer.chrome.com/docs/lighthouse/pwa/content-width -->
> [!CAUTION]
> **Caution:** PWA testing in Lighthouse is deprecated. For more information on its deprecation see [Chrome's updated Installability Criteria](https://developer.chrome.com/blog/update-install-criteria.md.txt). For guidance on testing, refer to the [PWA documentation.](https://developer.chrome.com/docs/devtools/progressive-web-apps.md.txt)

The viewport is the part of the browser window
in which your page's content is visible.
When your page's content width is smaller or larger than the viewport width,
it may not render correctly on mobile screens.
For example, if the content width is too large,
content may be scaled down to fit, making text difficult to read.

## How the Lighthouse content width audit fails

[Lighthouse](https://developer.chrome.com/docs/lighthouse/overview.md.txt)
flags pages whose width isn't equal to the width of the viewport:
![Lighthouse audit showing content not correctly sized for viewport](https://developer.chrome.com/static/docs/lighthouse/pwa/content-width/image/lighthouse-audit-showing-d4b33e60becd3.png)

The audit fails if `window.innerWidth` does not equal `window.outerWidth`.

> [!NOTE]
> **Note:** In the Lighthouse report UI the full PWA badge is given when you pass all of the audits in all of the PWA subcategories (**Fast and reliable** , **Installable** , and **PWA optimized**).

## How to make your page fit on mobile screens

This audit is a roundabout way of determining
if your page is optimized for mobile devices.
See Google's
[Responsive Web Design Basics](https://web.dev/articles/responsive-web-design-basics)
for an overview of how to create a mobile-friendly page.

You can ignore this audit if:

- Your site does not need to be optimized for mobile screens.
- The content width of your page is intentionally smaller or larger than the viewport width.

## Resources

- [Source code for **Content is not sized correctly for the viewport** audit](https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/content-width.js)
- [Responsive Web Design Basics](https://web.dev/articles/responsive-web-design-basics)