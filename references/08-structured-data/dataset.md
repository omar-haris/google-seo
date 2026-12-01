# Dataset (Google Dataset Search)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Dataset (Google Dataset Search)
- Qualifies: tables/CSV, collections, proprietary data files, images capturing data, ML files etc. schema.org Dataset (JSON-LD preferred) or W3C DCAT. Remove: robots meta (noindex).
- Sitemaps + sameAs; repositories: landing pages per dataset vs listing pages (markup on landing pages).
- Provenance: sameAs to canonical original for simple republication; isBasedOn for significantly changed/derived/aggregated; identifier (DOI, Compact Identifier).
- Text props ≤5000 chars (only first 5000 used).
- Required: description (50–5000 chars; Markdown allowed; \n new lines), name (unique per dataset). Recommended: alternateName, creator (Person/Org; ORCID via sameAs; ROR for orgs), citation (related academic articles, not dataset itself; include DOI), funder, hasPart/isPartOf, identifier, isAccessibleForFree, keywords, license (specific version URL), measurementTechnique, sameAs, spatialCoverage (Place, GeoCoordinates, GeoShape box "lat lon lat lon"), temporalCoverage (ISO 8601 interval, open-ended ".."), variableMeasured, version, url; includedInDataCatalog (DataCatalog); distribution DataDownload (contentUrl, encodingFormat). Tabular: CSVW.
- Troubleshoot: not in Dataset Search → no markup or not crawled; logo missing → Organization logo + business details.
