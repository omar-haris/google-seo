# Google Images / image SEO

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Google Images / image SEO
- Use <img src> (also inside <picture>); CSS background images NOT indexed.
- Image sitemap; may include other-domain (CDN) URLs; verify CDN domain in Search Console.
- Responsive images: srcset / picture, always fallback img src.
- Formats: BMP, GIF, JPEG, PNG, WebP, SVG, AVIF; extension should match type. Data URIs allowed (watch page size).
- Optimize speed & quality (PageSpeed Insights).
- Preferred image: schema.org primaryImageOfPage, or image on mainEntity; og:image. Use relevant representative image; not logo/generic or text-heavy; no extreme aspect ratios; high resolution.
- Structured data enables Google Images badges; image property required.
- Descriptive filenames (my-new-black-kitten.jpg, not IMG00023.JPG); translate filenames when localizing.
- Alt text most important; info-rich, in context; no keyword stuffing; inline SVG use <title>. Alt text acts as anchor text for image links.
- Reference same image with consistent URL (crawl budget/caching).
- Opt out of inline linking: if referrer is Google domain, return 200 or 204 with no content (not cloaking).
- SafeSearch labeling.
