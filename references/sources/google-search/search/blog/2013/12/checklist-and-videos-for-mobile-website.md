<!-- source: https://developers.google.com/search/blog/2013/12/checklist-and-videos-for-mobile-website -->
# Checklist and videos for mobile website improvement

Tuesday, December 10, 2013

> [!IMPORTANT]
> It's been a while since we published this blog post. Some of the information may be outdated (for example, some images may be missing, and some links may not work anymore).


Unsure where to begin improving your smartphone website? Wondering how to prioritize all the
advice? We just published a checklist to help provide an efficient approach to mobile website
improvement. Several topics in the checklist link to a relevant business case or study, other
topics include a video explaining how to make data from Google Analytics and Webmaster Tools
actionable during the improvement process. Copied below are shortened sections of the
[full checklist](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing). Please let us know if there's more
you'd like to see, or if you have additional topics for us to include.

## Step 1: Stop frustrating your customers

- Remove cumbersome extra windows from all mobile user-agents \| [Google recommendation](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing), [Most hated advertising techniques](https://www.nngroup.com/articles/most-hated-advertising-techniques/)
  - JavaScript pop-ups that can be difficult to close.
  - Overlays, especially to download apps (instead consider a banner such as [iOS 6+ Smart App Banners](https://developer.apple.com/library/ios/documentation/AppleApplications/Reference/SafariWebContent/PromotingAppswithAppBanners/PromotingAppswithAppBanners) or equivalent, side navigation, email marketing, etc.).
  - Survey requests prior to task completion.
- Provide device-appropriate functionality
  - Remove features that require plugins or videos not available on a user's device (for example, Adobe Flash isn't playable on an iPhone or on Android versions 4.1 and higher). \| [Business case](https://developers.google.com/search/blog/2013/06/changes-in-rankings-of-smartphone_11)
  - Serve tablet users the desktop version (or if available, the tablet version). \| [Study](https://www.nngroup.com/articles/tablet-usability/)
  - Check that full desktop experience is accessible on mobile phones, and if selected, remains in full desktop version for duration of the session (that is, user isn't required to select "desktop version" after every page load). \| [Study](https://www.nngroup.com/articles/mobile-site-vs-full-site/)
- Correct high traffic, poor user-experience mobile pages
[Video](https://www.youtube.com/watch?v=yoR4RY531qA)
- Make quick fixes in performance (and continue if behind competition) \| [Business case](https://www.webperformancetoday.com/2011/11/23/case-study-slow-page-load-mobile-business-metrics/)
[Video](https://www.youtube.com/watch?v=gy_m44X3I84)
- To see all topics in "Stop frustrating your customers," please see the full [Checklist for mobile website improvement](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing).

## Step 2: Facilitate task completion

- Optimize crawling, indexing, and the searcher experience \| [Business case](https://www.google.com/think/research-studies/mobile-path-to-purchase-5-key-findings)
  - Unblock resources (CSS, JavaScript) that are robots.txt disallowed.
  - Implement search-engine best practices given your mobile implementation:
    - [Responsive design](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing#responsive-design): Be sure to include CSS `@media` query.
    - [Separate mobile site](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing#separate-urls): Add `rel=alternate media` and `rel=canonical`, as well as `Vary: User-Agent` HTTP header which helps Google implement [Skip Redirect](https://developers.google.com/search/blog/2011/12/introducing-smartphone-googlebot-mobile).
    - [Dynamic serving](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing): Include `Vary: User-Agent` HTTP header.
- Optimize popular mobile persona workflows for your site
[Video](https://www.youtube.com/watch?v=J8etWr17yUE)

## Step Three: Convert customers into fans!

- Consider search integration points with mobile apps \| [Announcement](https://developers.google.com/search/blog/2013/10/indexing-apps-just-like-websites), [Information](https://firebase.google.com/docs/app-indexing/)
- Brainstorm new ways to provide value
  - Build for mobile behavior, such as the in-store shopper. \| [Business case](https://www.google.com/think/research-studies/mobile-in-store)
  - Leverage smartphone GPS, camera, accelerometer.
  - Increase sharing or social behavior. \| [Business case](https://blogs.adobe.com/digitalmarketing/digital-marketing/mobile/adobe-2013-mobile-consumer-survey-71-of-people-use-mobile-to-access-social-media/)
  - Consider intuitive/fun tactile functionality with swiping, shaking, tapping.

Written by
[Maile Ohye](https://developers.google.com/search/blog/authors/maile-ohye?rel=author),
Developer Programs Tech Lead