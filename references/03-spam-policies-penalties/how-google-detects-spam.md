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
