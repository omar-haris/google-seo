# ProfilePage

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## ProfilePage
- For creator sites (people/orgs sharing first-hand perspectives); other markup (Article/Recipe authors, forum posts) links to profile pages.
- Valid: forum/social user profile, news author page, blog "About Me", employee page. NOT: store home page, review site about unaffiliated organizations.
- Profile with recent activity: reference posts via url.
- Required: mainEntity (Person or Organization; correct type), mainEntity.name (real name; handle in alternateName).
- Recommended: dateCreated, dateModified (human-edited metadata), agentInteractionStatistic (FollowAction = following, LikeAction, WriteAction = posts, ShareAction), alternateName, description (byline/credential), identifier (internal ID), image (no placeholders), interactionStatistic (FollowAction = followers, LikeAction, BefriendAction; only platform's own stats), sameAs (external profiles).
