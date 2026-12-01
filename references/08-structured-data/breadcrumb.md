# Breadcrumb

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Breadcrumb
- Desktop all regions/languages. Represent typical user path, not necessarily URL structure; don't need home/top-level or the page itself necessarily.
- BreadcrumbList with ≥2 ListItems: itemListElement; ListItem item (URL or Thing with @id; omit for last item → page URL used), name, position (1 = start). Multiple trails allowed (multiple BreadcrumbLists).
