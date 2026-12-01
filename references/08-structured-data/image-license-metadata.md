# Image license metadata (Google Images "Licensable" badge, credits)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Image license metadata (Google Images "Licensable" badge, credits)
- All regions/languages. Pages accessible without login; Googlebot not blocked; image SEO; sitemap.
- Either structured data (ImageObject per page where image appears; must add on every page with the image) or IPTC photo metadata embedded in file (travels with image).
- ImageObject: contentUrl (required) + one of creator / creditText / copyrightNotice / license; license REQUIRED for Licensable badge; acquireLicensePage (checkout/contact page) recommended; creator (Person/Org, name).
- IPTC fields: Copyright Notice, Creator, Credit Line, Digital Source Type (trainedAlgorithmicMedia, compositeSynthetic, algorithmicMedia, compositeWithTrainedAlgorithmicMedia), Licensor URL (property of Licensor object), Web Statement of Rights (required for badge).
- C2PA: Google may show provenance in "About this image" if C2PA ≥2.1 and manifest signed by cert on C2PA Trust List.
- Removing metadata reduces file size but may be illegal in some countries (copyright info).
