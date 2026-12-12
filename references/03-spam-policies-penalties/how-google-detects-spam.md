# How Google detects spam (How Search Works page and the webspam reports)

Sources: https://www.google.com/search/howsearchworks/how-search-works/detecting-spam/ (read 12 Dec 2026; this
google.com page is not openly licensed, so only these notes are kept), and the webspam reports in
`../sources/google-search/search/blog/` (2016/05, 2017/04, 2018/06, 2019/03, 2020/06, 2021/04, 2022/04, 2023/04).
The guide file built on these notes is `../guide/20-spam-detection-and-sudden-drops.md`.

## How Search Works: "Detecting spam to bring you relevant and reliable results"
- "Our systems find 40 billion spammy pages every day."
- Why: spam repeats keywords, cloaks (shows Google different content than users), and hacked sites get turned into
  spam that redirects people to scams.
- How: clear guidelines (the spam policies) and an appeal process once violations are fixed.
  - **Automated detection** "can detect the vast majority of spam and keep it out of your top Search results".
  - **Manual review**: the spam removal team reviews pages and flags violations; when it takes manual action, Google
    tries to alert the creator (Manual Actions report).
  - **Reconsideration requests**: "We process all of the reconsideration requests we receive."
  - **Owner outreach**: communication and education for site owners.
- Transparency limit: Google does not reveal details that would let people game results. The 1999 PageRank paper
  led spammers to pay each other for links.
- **AI at scale**: "Utilizing machine learning and large language models, our spam-fighting systems are able to
  operate at an enormous scale - quickly analyzing vast quantities of material and identifying subtle patterns and
  connections that might indicate spammy sites even when the sites might appear legitimate at first glance."
- Links on the page: spam policies, Manual Actions help, reconsideration help, the 2022 webspam report, and the How
  Search Works pages on rigorous testing, ranking results and organizing information.

## Webspam reports, key facts
| Report (year covered) | Facts |
|---|---|
| 2015 (posted May 2016) | Hacked sites +180%; more thin, scraped content; 4.3M manual-action messages; 400,000+ spam reports, 65% acted on |
| 2016 (Apr 2017) | Hacked +32%; social engineering, unwanted software and ad injectors; mobile sneaky redirects through widgets and ad networks; Penguin real-time; 9M+ messages; 10,000+ structured-data manual actions; 180,000 spam reports, 52% spam |
| 2017 (Jun 2018) | Under 1% of visited results spammy, then halved; 80% of hacked sites removed from results; CMS UGC spam (worked with WordPress, Joomla); spam links almost halved; 90,000 reports acted on; 45M Search Console messages, 6M+ about manual actions |
| 2018 (Mar 2019) | Hacked spam down further; UGC spam −80%; link spam myths; 180,000 reports, 64% acted on; 186M messages, ~4M manual actions; Lighthouse SEO audit |
| 2019 (Jun 2020) | 25B spammy pages discovered per day; >99% of visits spam-free; 90%+ of link spam caught; auto-generated and scraped sites (fake buttons, heavy ads, redirects, malware) −60%; scams and fraud; 230,000 reports, 82% acted on; 90M messages, 4.3M manual actions; nofollow becomes a hint, `sponsored` and `ugc` added |
| 2020 (Apr 2021) | Google's own spam-fighting AI (SpamBrain); auto-generated and scraped content −80% vs a couple of years earlier; hacked detection +50%; 40B spammy pages per day; detection at crawl time (not indexed) and at serving time ("double-check if the content that matches might be spam … won't appear in the top search results"); fake Search Console verifications used to push spam through Request Indexing were caught; tech-support scams |
| 2021 (Apr 2022) | SpamBrain (launched 2018) found ~6× more spam sites than in 2020; less hacked and gibberish spam on hosting platforms; >99% of searches spam-free; link spam update; scammy results −40%; harassment and exploitative removal sites; product reviews updates; fights behaviour that "narrowly avoid[s] violating" the guidelines but is still manipulative |
| 2022 (Apr 2023) | SpamBrain 5× vs 2021, 200× vs launch; link spam: detects sites that build and sites that pass spammy links, 50× more than the previous link spam update; hacked detection 10×; better detection at crawl time, so spam is never indexed; scam clicks −50%, all languages; spam policies rewritten in Search Essentials; AI-generated content guidance: AI used mainly to manipulate rankings breaks the automatically generated content policy (now scaled content abuse) |
No webspam report was published after the 2022 one (checked 12 Dec 2026).

## blog.google posts on spam (read 12 Dec 2026; local copies in `../sources/google-help-other/blog-google/`, not public)
| Post | What it adds |
|---|---|
| "Why keeping spam out of Search is so important" (Danny Sullivan, 9 Jun 2020) | Spam = techniques that "mimic these signals without actually delivering on the promise of a high quality content". **Detection looks at behaviour, not only content**: "a low quality page might include the right words … so our language systems wouldn't be able to detect unhelpful pages from content alone. The telltale signs of spam are in the behavioral tactics used." 25B spammy pages found a day; most are recognised automatically and "don't rank well"; human reviewers study what slipped through and improve the systems "so that we catch the particular case and automatically detect many other similar cases". "Not all 'spam' is purposeful": manual actions come with a notice so owners can fix and ask for reconsideration |
| "Spotting and squashing spam on Search" (8 Jun 2018) | A page is "spammy" if it tries to fool or manipulate ranking. Hacked sites (80%+ removed from results in 2017). ~90,000 user reports acted on. Report spam, phishing, malware, or use "Send feedback" under results |
| "More content by people, for people in Search" (18 Aug 2022) | The helpful content update targets "content that seems to have been primarily created for ranking well in search engines"; first for English; testing showed the biggest gains for online education, arts and entertainment, shopping and tech content; example: movie pages that only aggregate other sites' reviews |
| "New ways we're tackling spammy, low-quality content on Search" (5 Mar 2024, updated 26 Apr 2024) | March 2024 core update targets pages that are unhelpful, have a poor experience or "feel like they were created for search engines", including "sites created primarily to match very specific search queries". Result: **45% less low-quality, unoriginal content** (40% expected). Scaled content abuse now covers content at scale "whether automation, humans or a combination are involved", e.g. "pages that pretend to have answers to popular searches but fail to deliver helpful content". Obituary spam named. Site reputation abuse enforced from 5 May 2024 |
| "Defending Search users from 'Parasite SEO' spam" (Pandu Nayak, 13 Nov 2025) | Responds to the European Commission's investigation of the site reputation policy. Principle: "A site can't pay or use deceptive measures to improve its ranking in Search." A German court had dismissed a similar claim. Enforcement has review and appeal |
| "Read our new report on how we use AI to fight scams on Search" (8 May 2025) | AI additions to scam systems stop "hundreds of millions of harmful and scammy results from appearing in Search every day" |
| "Our latest fraud and scams advisory" (10 Dec 2026) | Fraud rings **compromise third-party subpages** (municipal directories, unprotected .edu sites) and spam forums with fake helpline numbers; one group uploaded **hidden PDF brochures** with fake support numbers onto hijacked sites. "AI-powered Search defenses and Safe Browsing protections work together in real time to detect compromised third-party subpages" |
| "Our latest quality improvements for Search" (25 Apr 2017) | Ranking signals adjusted to surface authoritative pages and demote low-quality content; rater guidelines updated with examples of low-quality pages; 15% of daily searches are new |

## Other How Search Works pages (local copies in `../sources/google-help-other/howsearchworks/`)
- **Ranking results**: signals are meaning, relevance, quality, usability and context; their weight depends on the
  query (freshness matters more for news). Relevance uses keywords in headings and body and "aggregated and
  anonymized interaction data" turned into signals for machine-learned systems. Quality: signals of expertise,
  authoritativeness and trustworthiness, for example "if other prominent websites link or refer to the content".
  Usability counts when other signals are about equal. Ads never affect organic ranking.
- **Helping creators**: "While we share lots of general information about how Search works, we can't share specific
  details. Otherwise, bad actors and spammers would be further enabled to try to game our systems."
- **Rigorous testing**: in 2023, 4,781 launches, 16,871 live traffic experiments, 719,326 search quality tests and
  124,942 side-by-side experiments (figures on the page). External quality raters measure quality; "people don't
  choose or arrange results on Search".
- Other pages copied for reference: How Search Works hub, organizing information, information quality, our approach,
  maximizing access, features.
