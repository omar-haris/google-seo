# Favicon

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Favicon
- <link rel="icon" | "shortcut icon" | "apple-touch-icon" | "apple-touch-icon-precomposed" href> on HOME page; href relative or absolute; CDN ok.
- One favicon per hostname (subdomain ok; subdirectory not).
- Googlebot crawls home page & redirects; Googlebot-Image crawls favicon; not blocked.
- Square 1:1, ≥8x8 px, recommend >48x48. Formats BMP, GIF, ICO, PNG, JPEG, PPM, TIFF [SVG also supported per HTML standard? doc lists these]. Stable URL. Brand-representative; inappropriate → default icon.
