# Google Search Essentials
### 2.1 Technical requirements (the minimum)
1. Googlebot is not blocked. The page is public, needs no login and isn't disallowed in robots.txt.
2. The page returns **HTTP 200**. Error pages are not indexed.
3. The page has indexable content: a supported file type and nothing that breaks the spam policies.
- Check with the URL Inspection tool, the Page Indexing report and the Crawl Stats report.

### 2.2 Key best practices
- Create helpful, reliable, people-first content.
- Use the words people search with, and put them in prominent places: the title, the main heading, alt text and link text.
- Make your links crawlable (`<a href>`).
- Tell people about your site through communities and promotion.
- Follow the best practices for images, video, structured data and JavaScript.
- Turn on the search features that fit your site.
- Use the right controls to opt content out.

### 2.3 Spam policies (all of them)
Breaking these can lower a page's ranking or remove it entirely. Enforcement is automated (SpamBrain), plus human manual actions. The policies also cover attempts to manipulate generative AI responses.
- **Cloaking**: showing different content to users and to search engines in order to manipulate. A paywall is fine if Google sees the same full content as subscribers and you follow Flexible Sampling.
- **Doorway abuse**: many near-identical sites or city/region pages that funnel users to one destination, or pages that look more like search results than a browsable hierarchy.
- **Expired domain abuse**: buying an expired domain to host low-value content on its old reputation (for example, casino content on a former school's site).
- **Hacked content**: code injection, page injection, content injection (hidden links or text) and malicious conditional redirects.
- **Hidden text and link abuse**: white-on-white text, text behind images, off-screen CSS, font-size or opacity 0, or a link on a single tiny character. **Allowed**: accordions, tabs, sliders, tooltips and screen-reader-only text.
- **Keyword stuffing**: lists of phone numbers, blocks of cities, unnatural repetition.
- **Link spam**:
  - Buying or selling links that pass ranking credit, whether for money, goods or free products.
  - Excessive link exchanges and automated link building.
  - Links required by terms of service without letting the site qualify them.
  - Advertorials, guest posts or press releases with optimised followed links.
  - Low-quality directory and bookmark links, widget links, and footer or template links across many sites.
  - Optimised forum signature links, and low-value content made only to carry links.
  - Paid links are fine with `rel="sponsored"` or `rel="nofollow"`.
- **Machine-generated traffic**: automated queries and rank-scraping of Google without permission.
- **Malicious practices**: malware, unwanted software, and **back button hijacking** (interfering with browser history). Back button hijacking counts even when the code comes from an ad vendor, and it applies in Discover too.
- **Misleading functionality**: fake generators, or "tools" that lead to ads instead.
- **Scaled content abuse**: many pages made mainly to manipulate rankings, however they are produced. Examples are AI-generated pages with no added value, scraped or synonymised or auto-translated content, stitched content, networks of sites that hide the scale, and keyword-filled nonsense pages. If you host such content, keep it out of Search.
- **Scraping**: republishing others' content without adding value, with light rewrites, or as embed-only compilations.
- **Site reputation abuse**: third-party content published mainly to ride on the host site's ranking signals, such as a sponsored payday-loan page on an education site.
  - **Not** abuse: wire services, syndicated news, UGC, editorial columns, advertorials meant for the publication's own readers, and properly marked affiliate links.
  - Human review weighs consistency of presentation, quality, authorship and editorial responsibility, and whether the content is duplicated elsewhere.
  - Outside the EEA, the result is a manual action. Inside the EEA, the section is ranked separately from the rest of the domain rather than given a manual action.
- **Sneaky redirects**: sending search engines and users to different content, or redirecting only mobile users to spam. Site moves, consolidation and post-login redirects are fine.
- **Thin affiliation**: copied merchant descriptions and cookie-cutter affiliate networks. Good affiliate sites add original reviews, testing, price information and comparisons.
- **User-generated spam**: spam accounts, forum spam, comment spam, spam file uploads.
- **Other demotions**:
  - Many valid legal removals (copyright, defamation, counterfeit goods, court orders) lead to a site-wide demotion. CSAM is always removed.
  - Personal-information removals involving exploitative removal practices, doxxing or non-consensual explicit imagery lead to demotion.
  - **Policy circumvention**, such as moving to new subdomains or sites to keep violating, can cost eligibility for features like Top Stories and Discover, or lead to wider removal.
  - **Scams and fraud**: impersonating businesses, and fake support numbers or contact pages.
- Recovery takes months. For a manual action, fix every affected page and file a reconsideration request in the Manual Actions report. After a **link spam update**, the benefit from spam links is lost for good and can't be regained.
