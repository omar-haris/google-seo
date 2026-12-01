# Discussion forum (DiscussionForumPosting / SocialMediaPosting)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Discussion forum (DiscussionForumPosting / SocialMediaPosting)
- For UGC first-hand perspectives (forums, social platforms). NOT for site-authored articles/blogs (even with comments) or product user reviews. Q&A-structured forums → QAPage instead. Include ENTIRE text of each post/comment.
- Nest comments under post (tree for threaded; linear under original). Single-post URL → mainEntity; list pages: link posts via url, don't mark one as main entity.
- Prefer Microdata/RDFa (markup overlays visible HTML) — exception to JSON-LD preference.
- Required: author (+author.name), datePublished, one of text/image/video (unless representing a post with external url on list pages).
- Recommended: author.url (profile page, ProfilePage markup), comment (in page order), commentCount, creativeWorkStatus "Deleted", dateModified, digitalSourceType (TrainedAlgorithmicMediaDigitalSource for LLM content, AlgorithmicMediaDigitalSource for bots; default human), headline (don't duplicate/truncate text), image (no placeholder/author icons), interactionStatistic (LikeAction, DislikeAction, ViewAction, CommentAction/ReplyAction, ShareAction), isPartOf (subforum), sharedContent (WebPage, ImageObject, VideoObject, quoted post/comment), text, url (canonical; first page for multi-page), video. Comment: same props + url of specific comment.
