# QAPage

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## QAPage
- One question followed by answers; USERS must be able to submit answers. Valid: forum single question, product support Q. NOT: site-written FAQ with no user answers, product page with many Qs, how-to/blog/essay answering a question. Don't apply to whole site if not all eligible; not for multi-question FAQ pages; not for ads; full text of Q & A; comments → Comment not Answer. No obscene/profane/sexual/violent/hate content. Education homework Q&A may get education Q&A carousel.
- QAPage mainEntity Question (exactly one). Question required: answerCount, acceptedAnswer or suggestedAnswer (≥1), name (short form). Recommended: author (+url), comment, commentCount (answerCount + commentCount = total replies), dateModified, datePublished, digitalSourceType (TrainedAlgorithmicMediaDigitalSource / AlgorithmicMediaDigitalSource), image, text (long form), upvoteCount (aggregate), video.
- Answer required: author, text (full); recommended: author.url, comment, commentCount, dateModified, datePublished, digitalSourceType, image, upvoteCount, url (direct link #answer1 strongly recommended), video. Comment: text, author, url, nested comment, dates, image, video.
