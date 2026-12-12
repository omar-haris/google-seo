# Everything that can REMOVE, DEMOTE or RESTRICT a site (risk register)
Use this register when someone asks "why did we drop or disappear?" or "is this safe?". There are five ways Google reduces visibility, plus some non-penalty causes. Identify which one applies before you recommend anything. For how spam is detected (at crawl time, again after indexing, then by people), the step-by-step triage of a sudden drop, and the patterns that get AI-built sites demoted, read `20-spam-detection-and-sudden-drops.md`.

| Mechanism | What happens | Where you see it | How to recover |
|---|---|---|---|
| **Algorithmic spam demotion** (SpamBrain, spam updates) | Pages or the whole site rank lower or vanish; no notice | Only as a traffic drop; check the Search Status Dashboard for spam updates | Fix it, then wait months while the systems re-learn. Gains from link spam are lost permanently |
| **Manual action** (human reviewer) | Part or all of the site is demoted or omitted, usually with no visible label | Manual Actions report + email | Fix **every** affected page, then file a reconsideration request (takes days to weeks; link cases take longer) |
| **Security issue** (Safe Browsing) | Warning label in results, a "Deceptive site ahead" interstitial, hacked pages dropped | Security Issues report | Clean up, then request a review. Repeat offenders can't request reviews for 30 days |
| **Content-policy or legal removal** | A URL is removed (DMCA, local law, Right to be Forgotten, personal information). Many valid removals lead to a **site-wide demotion** | Search Console messages, Lumen notices | Counter-notice or appeal; fix the cause |
| **Feature ineligibility** | The site keeps ranking but loses rich results, Discover, Top Stories, AI features or SafeSearch visibility | Rich result reports, Discover/News manual actions, SafeSearch tests | Fix the markup or content policy issue, then request reconsideration or a SafeSearch review (wait 2–3 months) |
| **Not a penalty** | Core updates, competitors improving, falling demand, technical errors | Search Status Dashboard, Page Indexing, Crawl Stats | Improve quality site-wide, or fix the technical problem. There's nothing to "appeal" |

### The 16 manual action types and how to fix each
1. **Back button hijacking**: remove the code or third-party import responsible. Repeat violations lead to further actions and can hurt the whole site's ranking.
2. **Site abused with third-party spam**: spam in forums, guestbooks, social features, file uploaders, free hosting or internal search pages.
   - Only the spam pages are hit, but too much spam affects how Google judges the whole site.
   - Find it with searches like `site:domain viagra` or `site:domain "free movie watch online"`. Look for gibberish, commercial usernames ("Discount Insurance"), and traffic spikes on newly created URLs.
   - Fix: block spam terms (streaming, download, adult, gambling, pharma), add `rel=ugc`, move UGC into one path, and noindex internal search pages.
3. **User-generated spam**: advert posts, off-topic links, auto-generated profiles.
4. **Spammy free host**: when a large share of a host's sites are spam, the **whole hosting service** can be actioned.
5. **Structured data issue** (rich results are removed). Typical triggers:
   - Markup on hidden content, or markup that doesn't match the page.
   - Reviews written by the business itself.
   - No way for users to submit reviews, or no clear source for them.
   - A company marked as a Product, or a non-product marked as Product.
   - Events that are really promotions, or non-events (holidays, coupons) marked as events.
   - Non-recipes marked as Recipe (a recipe needs ingredients and steps).
   - Several items aggregated into one element on a list page.
   - Jobs: a fee to apply, fake or not-hiring jobs, a misleading location, a job request marked as a job offer, JobPosting on a listing page or on an expired job, the wrong employer, an incomplete description.
   - ClaimReview with no reference, or one that doesn't match the verdict.
6. **Unnatural links to your site**: export your links (Top linking sites / Latest links). Make a good-faith effort to remove bad links or get them nofollowed. Disavow only what you couldn't remove, using `domain:` lines. **Disavowing everything blindly gets the request rejected**, and you must not disavow organic links. Document what you did.
7. **Unnatural links from your site**: remove paid or exchanged links, or qualify them with `nofollow`/`sponsored`.
8. **Thin content with little or no added value**: thin affiliate pages, scraped content, low-quality guest posts, doorway pages.
9. **Cloaking and/or sneaky redirects**: compare what URL Inspection fetches with what a user sees. Look for conditional redirects (only for Google referrers, or only for certain IP ranges) in JavaScript, `.htaccess`, plugins and ad scripts.
10. **Major spam problems** ("pure spam"): scaled content abuse, cloaking, and repeated or egregious violations. **This usually removes the whole site.**
11. **Cloaked images**: images overlaid or swapped for Google. The only allowed difference is the inline-linking opt-out (return 200 or 204 with no content to Google referrers).
12. **Hidden text and/or keyword stuffing**: check for text the same colour as the background (press Ctrl+A to reveal it), CSS-hidden text, and repeated words in the body, `<title>` and alt text.
13. **AMP content mismatch**: the AMP page isn't shown; the canonical is shown instead.
14. **Sneaky mobile redirects**: often caused by ad scripts or hacks. Remove third-party scripts one at a time and test from Google results on a phone. Watch for drops in mobile time-on-site. Use transparent ad networks.
15. **News and Discover policy violations**: dangerous content; deceptive practices (coordinated deception, the "good neighbor" policy, impersonation, hiding links to governments or political groups, hiding your country of origin); harassment; hate; manipulated media; medical content that contradicts consensus; misleading (clickbait) content; sexually explicit content; terrorist content; lack of **transparency** (no dates, bylines, author, publisher or contact information); violence and gore; profanity. Reconsideration needs **evidence of changed editorial practices** (new policies, an editorial board).
16. **Site reputation abuse**: affects only the third-party section, and doesn't apply to EEA users.
    - Fixes: move the content to a **new** domain (link to it with nofollow and **don't redirect**), noindex it (don't block it in robots.txt), redo it as genuine first-party content, or remove it.
    - **Moving it to a subdomain or subdirectory can be treated as circumvention** and lead to broader action. Moving it onto another established site can create the same problem there.
- Reconsideration requests should explain the issue, the steps you took and the results. Don't resubmit while a request is pending; repeated premature requests slow things down and can get you flagged as a repeat offender. If you **bought** a domain with a history, say so in the request.

### Security issue types (Security Issues report)
Hacked: Malware / Code injection / Content injection / URL injection; Deceptive pages; Deceptive embedded resources (usually ads); Harmful downloads; Links to harmful downloads; Unclear mobile billing; Possible phishing on user login; Suspected deceptive pages; Uncommon downloads. Fix the issue across the whole site before requesting a review.

### Search content policies (removal or demotion beyond spam)
- **Overall** (any result): CSAM is always blocked. Highly personal information can be removed (doxxing, explicit images shared without consent, fake pornography, ID or financial details). Valid legal removals: DMCA, local laws (for example, glorifying the Nazi party in Germany), the EU "Right to be Forgotten". **A high volume of policy violations on one site leads to site-wide demotion.**
- **Search features** (snippets, panels, carousels, rich results, autocomplete, spoken answers, and in practice AI features too). Content is ineligible for features if it contains:
  - Advertisements disguised as content.
  - Dangerous content (self-harm, eating disorders, drug abuse).
  - Deceptive practices (impersonation, hidden ownership or affiliation).
  - Harassment, hate, or manipulated media.
  - **Medical claims against scientific consensus.**
  - Sexually explicit, violent-extremist, gory or profane content.
- **Discover-specific rules**: ads must not outweigh the content; sponsorship and affiliate interests must be disclosed; previews must not mislead (no clickbait); news sources must be transparent (dates, bylines, authors, publisher, company, contact). Repeated violations can make a site **permanently ineligible for Discover** and Chrome's "Articles for you".

### Algorithmic demotion triggers (no notice is given)
- **Removal-based**: many valid copyright or legal removals, many personal-information removals on sites with exploitative practices, or sites with a significant proportion of CSAM.
- **Quality**: a site-wide lack of helpful content (formerly the helpful content system, now part of core ranking); thin or poor reviews (reviews system); **expired-domain repurposing**; scaled or AI-generated mass content; doorway networks; scraped feeds.
- **Policy circumvention**: spinning up new subdomains, directories or domains to keep violating. The result is broader removal and loss of features such as Top Stories and Discover.
- **Things that are not penalties**: duplicate content within your own site, 404s, low word count, missing structured data, the TLD, buying ads, competitors linking spam to you (Google works to stop negative SEO from hurting you), and missing E-E-A-T labels.

### What quality raters label "Lowest" or "Low" (rater guidelines, 10 Dec 2026)
Raters don't change rankings directly, but their labels show what the systems are designed to demote.
- **Lowest**:
  - A harmful or deceptive purpose, or a page that exists only to benefit its owner.
  - Hacked, defaced or spammed pages, or gibberish.
  - Main content with no effort, originality or added value; "**all or almost all** main content copied, paraphrased, embedded, **auto- or AI-generated**, or reposted with little effort". Crediting the source doesn't fix this.
  - Extremely misleading titles.
  - Main content deliberately buried under ads or interstitials.
  - No ownership or responsibility information on YMYL pages.
  - A very negative reputation, harmfully misleading claims (against expert consensus), or scams.
  - **Expired domain abuse** (spotted through Internet Archive ownership or topic changes), site reputation abuse (including white-label coupons, or an established site expanding into a new topic mainly with freelance content), and **scaled content abuse**. Scaled abuse is rated Lowest even when the creation method can't be confirmed.
  - **Pages with fake dates** that make old content look new, and outdated information that could harm (old medical advice shown as current): rated Low or Lowest (new in Dec 2026, §9.4).
  - Scaled content abuse is judged "after looking at several pages on the website": the pattern across the site, not one page.
- **Low**:
  - Inadequate effort; slightly misleading titles (for example, implying a confirmed release date).
  - Ads or extra content that significantly distract (sticky ads that are hard to close, interstitials demanding an app download). A single easy-to-close pop-up is usually fine.
  - **Filler content** that pushes the main content down.
  - Not enough information about the site or creator (transaction sites need contact and customer-service details).
  - Exaggerated claims of expertise; reviewers who never used the product.
  - "Best" lists summarised from other people's reviews; reposts without commentary.
  - **Mildly misleading main content**, such as clearly exaggerated product claims (new in Dec 2026, §5.2.3).
- Updating a page often does not make it High quality, and a page that is never updated is not automatically Low (§9.4).
