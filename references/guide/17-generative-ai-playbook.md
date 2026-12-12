# Generative AI: full playbook
### Using AI to create content (what's allowed)
- **Allowed**: AI or automation that helps make helpful, original content (Google points to sports scores, weather and transcripts as examples). "Using AI doesn't give content any special gains. It's just content."
- **Spam**: using automation or AI *primarily to manipulate rankings*; generating many pages without added value; scraping plus synonymising or translating; building pages for every fan-out query; networks of sites that hide the scale.
- **Red flags that raters and the systems pick up**: AI boilerplate ("As an AI language model", generic openings, endings that cut off); pages with only common facts or heavy overlap with reference sites; repetitive or incoherent Q&A; auto-generated affiliate or "error code" pages built from templates; thousands of machine-translated pages with no human review.
- **Requirements**:
  - Get a human to fact-check every claim **and** the metadata (title, meta description, alt text, structured data). YMYL content must match expert consensus.
  - Add real first-hand experience, data, testing and a clear point of view (non-commodity content).
  - Use accurate bylines with real authors (author pages, credentials). **Never fabricate authors** (AI headshots, fake credentials). Listing "AI" as the byline author is "probably not the best way" to disclose.
  - Disclose AI use where readers would ask "How was this created?". Explain how and why AI was used.
  - Label AI images: IPTC `DigitalSourceType` `trainedAlgorithmicMedia` (or `compositeWithTrainedAlgorithmicMedia`), and C2PA where possible.
  - Merchant Center: AI-generated images need IPTC `TrainedAlgorithmicMedia`, and AI-written product titles and descriptions must be labelled.
  - Discussion forum / Q&A markup: set `digitalSourceType` to `TrainedAlgorithmicMediaDigitalSource` for LLM-written posts and `AlgorithmicMediaDigitalSource` for bots.
  - Publish at a human pace with editorial review. Scale alone isn't the problem; **scale without value** is.

### Getting into AI Overviews and AI Mode
- They are built on core ranking and quality systems with grounding (RAG) and **query fan-out**: the model runs several related searches and cites pages that **corroborate** each claim. AI Overviews only appear when they add value. There are extra safety checks for YMYL topics and breaking news.
- **Eligibility**: the page is indexed, eligible for a snippet (no `nosnippet` or very low `max-snippet`), and the Search generative AI control is set to **Include** (the default). There are **no other technical requirements**.
- Ways to improve your chances:
  - Be the best source for the sub-questions fan-out will generate. Cover them naturally on one strong page; don't write a thin page per variant.
  - Put clear, citable facts in **text** (not only in images or video), with sources and a visible date. Keep them current, and don't change dates without real changes.
  - Make sure crawling isn't blocked by your CDN, WAF or bot protection (Googlebot, Googlebot-Image). Allow **Google-Agent** for agentic tasks.
  - Use internal links, good page experience, and supporting images and video.
  - Keep structured data matching the visible content. Keep Merchant Center feeds and Business Profile accurate, because AI answers use them for products and local queries.
  - Build trust with author and About pages and clear sourcing. Clicks from AI Overviews tend to be higher quality.
- **No need for** llms.txt, chunking, special AI schema, AEO/GEO rewrites or bought "mentions". Inauthentic mentions don't help and can become link or deception spam.
- **Measure** with the **Generative AI performance report** (Search Console; available worldwide since 31 Aug 2026). It shows impressions in AI Overviews and AI Mode by page, country, device and date, and separates **Web: text** from **Web: multimodal** (Lens, Circle to Search, image uploads). It excludes Search Labs; Discover has its own report. If the report is missing, the site has too few impressions or is excluded. These clicks are also counted in the normal Performance report (Web).

### Controls: choose the right one
| Goal | Control |
|---|---|
| Stay in Search but remove links and content from AI Overviews, AI Mode and Discover AI | **Search generative AI control** → *Exclude* (Search Console > Settings; takes 1–2+ days; child properties inherit from their nearest configured parent; it isn't a ranking signal and doesn't affect training) |
| Stop Gemini training and non-Search grounding while staying in Search and AI Overviews | `User-agent: Google-Extended` + `Disallow: /` in robots.txt (no Search effect; not a crawler; each syndicating domain needs its own) |
| Limit how much text is shown or used as AI input | `max-snippet:[n]`, `data-nosnippet`, or `nosnippet` (blocks all snippets **and** use as AI input) |
| Remove completely, including AI | `noindex` |
| Block R&D crawling | `User-agent: GoogleOther` |
| Paywalled content shown as a snippet in AI | Paywall structured data + `max-snippet` / `data-nosnippet` |
| Text-to-speech | `<meta name="google" content="nopagereadaloud">` |
| Future industry-wide AI-training opt-out | Google plans to support `user-agent: __usage_ai-training` (early 2027) |
- Excluding your site doesn't stop **other** sites' similar content from appearing, and models may still mention or link you based on other sites. Google may also still use your content for general understanding of language.
- **Misattribution**: use the Feedback link under the AI response. If the issue is on your page, fix it and request a recrawl, or use the Removals tool (about 6 months) if urgent. If a syndication partner is being credited, ask them to noindex. If someone copied you, file a DMCA request.

### AI agents visiting your site
- **Google-Agent** is a user-triggered fetcher and ignores robots.txt. Its IPs are in `user-triggered-agents.json`, and it is experimenting with Web Bot Auth signatures (`agent.bot.goog`). Allow it in your CDN or WAF *above* any data-centre, ASN or "AI bot" block rules. Skip CAPTCHAs for it, cover in-journey actions (search, filters, cart, booking, XHR/GraphQL/api endpoints), exempt it from per-IP rate limits (many users share its egress pool), and keep the IP lists synced.
- Agents read screenshots, the DOM and the accessibility tree, so use semantic HTML, accessible labels and stable flows (see web.dev's guide to AI-agent-friendly sites). For commerce, the Universal Commerce Protocol (ucp.dev) is emerging, and Business Agent is available through Business Profile.

### Common AI mistakes that cause demotion
1. Publishing hundreds of AI articles on topics outside your expertise to chase traffic (scaled content abuse; Lowest).
2. AI rewrites of competitors' pages (scraping or paraphrasing; no added value).
3. Fake AI personas as authors, or invented credentials (deception; untrustworthy).
4. AI-generated reviews, or reviews without real testing (reviews system; fake-review policies; structured data manual action).
5. Auto-translating the whole site with no review (no effort; scaled content).
6. Pages for every fan-out or long-tail variant (doorway and scaled content abuse).
7. AI-generated product schema or FAQ content that isn't visible on the page, or doesn't match it (structured data manual action).
8. Unreviewed AI health or finance advice (harmfully misleading; YMYL Lowest; medical-content policy).
9. Bumping dates or "refreshing" with AI paraphrases and no substantial change (search-engine-first content). The rater guidelines of 10 Dec 2026 rate "pages with fake dates" Low or Lowest (§9.4).
10. Letting AI chatbots or UGC tools publish indexable pages without moderation (UGC spam; third-party spam manual action). Noindex those by default.
