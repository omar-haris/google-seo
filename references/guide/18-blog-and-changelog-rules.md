# Rules found only in the blog and changelog (2023–2026), plus the update timeline
These are official Google statements from the Search Central Blog and the documentation changelog that are easy to miss in the main docs.

**Spam, penalties and site reputation**
- Spam policies explicitly apply to **generative AI responses** in Search too (May 2026). Google may use **spam reports** to take manual action (Apr 2026).
- Site reputation abuse covers third-party content **whatever the first-party involvement** (white-label deals, licensing, partial ownership). Google doesn't take a site's claims about how content was made at face value (Nov 2024).
- Third-party content means content from users, freelancers, white-label services or non-employees. Freelance or affiliate content **on its own** isn't a violation; it becomes one only when it's placed to exploit the host's ranking signals. Coupon sections are fine when the publisher sources coupons directly from merchants, not from white-label services.
- **Noindexing violating content does not remove the manual action automatically.** Reply to it and file a reconsideration request.
- **Section treated as a separate site ≠ penalty.** Google detects sections that are independent of or starkly different from the main site and ranks them as standalone sites. The traffic loss from losing site-wide signals isn't a demotion or a spam finding.
- Since 30 Aug 2026, site reputation manual actions affect results **only outside the EEA**. Inside the EEA, the section may be ranked independently instead. Eligible sites can take disputes to **mediation** after a reconsideration request.
- Expired domain abuse "isn't something people accidentally do". Using an old domain for a new, original, people-first site is fine.
- Back button hijacking has been enforced since **15 June 2026** through manual actions or automated demotions. It often comes from ad or library code.
- Third-party "authority" or "reputation" scores (DA, DR, trust scores) **don't correspond to any Google signal**. Ranking is mostly page-level, with some site-wide signals.
- After a **non-spam** update, a drop isn't a spam problem. After a **spam** update, either the site was judged spammy or spam links that helped it were discounted.
- **Indexing API** submissions go through spam detection, and exceeding quotas can get access revoked. The default quota is only for setup and testing.
- Sites with a high proportion of non-consensual fake explicit imagery or CSAM are demoted. Sites hosting explicit videos that **don't let Googlebot fetch the video files** can drop significantly, especially in Video mode.

**AI and generative AI**
- AI Overviews and AI Mode clicks, impressions and positions are counted in the Performance report the same way as featured snippets. AI Mode has counted toward the totals since June 2025.
- The **multimodal** search-type filter (Sept 2026) covers Lens, Circle to Search, image uploads and Chrome's "Search this image".
- **llms.txt**: not needed for Google Search and has no positive or negative effect. It's fine to keep for other services.
- **Preferred sources** now apply in AI Overviews and AI Mode too, in all languages (2026).
- More restrictive preview controls mean less of your content is featured in AI experiences.
- Measure the value of visits (conversions, engagement), not only clicks. Google says AI Overview clicks are higher quality.
- **AI training**: Google-Extended controls Gemini Apps and training, **not Search**. Sites that explicitly allow Google-Extended can be grounded and cited in Gemini Apps. Google plans to support the shared IETF AIPREF training opt-out token in robots.txt in 2027. If you use that token without a Google-Extended rule, Google will treat it as disallowing Google-Extended.

**Discover**
- The Feb 2026 Discover core update favours locally relevant content from sites in the user's country, cuts sensationalism and clickbait, and rewards in-depth, original, timely content.
- Discover judges expertise **topic by topic**: a strong gardening section can earn gardening expertise, but a single off-topic article won't.

**Technical**
- Googlebot is one client of a shared crawling platform.
- The 2 MB limit includes response headers. Each resource has its own counter, and the renderer (WRS) fetches JS, CSS and XHR but not images or video.
- The renderer is stateless.
- Pages that return a **non-200** status **may not be rendered**.
- If you might want a page indexed, don't put noindex in the original HTML and hope JS removes it.
- **CDN moves**: crawl rate rises with faster responses while a cold cache sends every miss to your origin.
  - Pre-warm the cache with your top, seasonal and most-crawled URLs.
  - Allow verified bots instead of using blanket bot protection, which makes Googlebot fail challenges, back off, and pages drop out.
  - Use 429 or 503 for a few hours, and never for more than 1–2 days.
- Google's IP range files are now at developers.google.com/crawling/ipranges/.
- Large sites with separate mobile HTML must include **all desktop links on mobile**, or discovering new pages slows down.
- Images are extracted only from `img src`. Google uses both schema.org image markup and `og:image` to choose thumbnails.
- AMP: since July 2026 Google sends users directly to the publisher's AMP host, with no AMP Cache or signed exchange needed. AMP ranks like any other page.
- `robots.txt` fields that aren't documented aren't supported. `noarchive` is historical, and there's no need to remove it.
- Use Change of Address for **every** subdomain variant, including www and non-www.
- Smaller core updates happen all the time, so improvements can lift rankings without waiting for the next big core update.

**Structured data and appearance**
- New review-snippet guideline (July 2026): **no fake or undisclosed incentivised reviews**. Only accept ratings that come with a review comment and the author's name.
- Avoid indicating the reviewed item in more than one way.
- Events must be bookable by the general public at a physical location; the online-event properties were removed.
- The Recipe `image` doesn't affect which image is shown as the text-result image.
- Offer-level return policies support only a subset of the options. Merchant return policies and loyalty programs are defined under Organization (or in Merchant Center). Shipping and returns loyalty benefits aren't supported.
- Precedence: Merchant Center feed > Search Console settings > product markup > organization markup.
- Avoid flight prices in titles. `og:title` can be used as a title-link source.
- In BigQuery bulk exports, filter retired appearance fields with `IS NOT TRUE`, because they become NULL.

**Ranking update timeline (Search Status Dashboard, as of 29 Nov 2026)**
- 2026:
  - **December 2026 core update (started 24 Nov 2026, still rolling out)**
  - November core update (10 Nov)
  - September spam update (24 Sep)
  - August spam update (18 Aug)
  - June spam update (24 Jun)
  - May core update (21 May)
  - March core update (27 Mar)
  - March spam update (24 Mar)
  - February Discover core update (5 Feb)
- 2025: December core (11 Dec), August spam (26 Aug), June core (30 Jun), March core (13 Mar).
- 2024: December spam and December core, November core, August core, June spam, March spam and March core (the March core update took 45 days and introduced the three new spam policies).
- Core updates usually take about 2 weeks to roll out. Always check the dashboard before diagnosing a drop. Wait for the rollout to finish, plus at least 1 week, before comparing.
