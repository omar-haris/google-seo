# Intro to structured data

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Intro to structured data
- Case studies: Rotten Tomatoes +25% CTR; Food Network +35% visits; Rakuten 1.5x time on page, 3.6x interaction on AMP with features; Nestlé +82% CTR.
- Markup on the page it describes; no blank pages just for SD; no markup of invisible info.
- Google Search Central docs are definitive (not schema.org) for Google behavior. Required props mandatory; fewer complete accurate recommended props > many sloppy ones. sameAs & other schema.org may be used generally.
- Formats: JSON-LD (recommended; can be injected dynamically), Microdata, RDFa — all equally fine if valid.
- Validate: Rich Results Test (dev) + Rich result status reports (post-deploy; templates break).
- Measure: before/after test on stable pages with months of SC data; confirm via URL Inspection; compare in Performance by URL.
