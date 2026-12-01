# AMP

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## AMP
- Indexed like any page; same standards. Can be rich results / Web Stories. Desktop AMP doesn't get search-specific features.
- Must follow AMP HTML spec & be valid; same content/actions as canonical; sensible URL scheme (amp.example.com/x or /amp/x, or /myarticle/amp, myarticle.amp.html); structured data policies; same SD on canonical and AMP.
- Linking: AMP page must link to canonical (rel=canonical, may be itself); canonical non-AMP has rel="amphtml". Don't robots-block. Validate with AMP Test Tool, Rich Results Test, AMP status report.
- Remove: all versions → delete + Remove outdated content tool; AMP only → remove rel=amphtml, 301/302 AMP to canonical (or 404 to remove elsewhere); CMS unpublish/disable.
