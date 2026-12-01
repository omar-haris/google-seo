# Book actions (feed-based; ReadAction/BorrowAction)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Book actions (feed-based; ReadAction/BorrowAction)
- Work vs Edition: Book (Work) top-level with workExample (≥1 Edition). Group editions under same work. Library = LibrarySystem + Library members (each member in ≥1 system).
- ISBN-13 main reconciliation signal (convert ISBN-10); alternatives OCLC Number, LCCN, JP e-code (PropertyValue identifier, numeric only). At least one edition with identifier.
- Links canonical with book info; read/borrow link must directly support purchase/borrow.
- Feeds: Book feed (sellers); Book + separate Library feed (lenders); Google support contacts you. Files <1 GB uncompressed (split); zip/gz/tar/etc; .json; can use sitemap index. No stale entities (expired availabilityEnds); production URLs; canonical; each entity unique @id, url, urlTemplate. @context https://schema.org.
- Hosting: Google Cloud Storage, HTTPS (user/pass or client certs), SFTP, AWS S3. Review of deep links by Google. Update daily recommended; fetched once a day, indexed within ~2 days; no real-time.
- DataFeed root: @context, @type DataFeed, dataFeedElement (Books OR LibrarySystems), dateModified.
- Work required: @id, @type Book, author, name, url, workExample; recommended sameAs (Wikipedia/Wikidata/VIAF/LoC).
- Edition: bookFormat (AudiobookFormat, EBook, Hardcover, Paperback), inLanguage (ISO 639-1), isbn, potentialAction; optional author (if different), bookEdition, datePublished, identifier, name (if different), sameAs, url.
- ReadAction: expectsAcceptanceOf Offer (category nologinrequired|free|subscription|purchase|rental; eligibleRegion Country ISO 3166-1; availabilityStarts/Ends; price required for purchase/rental; priceCurrency ISO 4217), target EntryPoint (actionPlatform DesktopWebPlatform/AndroidPlatform/IOSPlatform; urlTemplate).
- BorrowAction: lender LibrarySystem @id, target EntryPoint.
- LibrarySystem: @id, additionalProperty librarytype (public, academic, corporate, government, school, special), member Library, name, url. Library member: @id, @type Library, location PostalAddress (addressCountry, addressLocality, addressRegion, postalCode, streetAddress), name.
