# Overview of Google crawlers & fetchers

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Overview of Google crawlers & fetchers
- Categories: common crawlers (Googlebot etc.; always respect robots.txt for automatic crawls), special-case crawlers (e.g., AdsBot; agreements; AdsBot ignores global * group), user-triggered fetchers (e.g., Site Verifier; ignore robots.txt).
- Distributed datacenters; mainly US IPs; if site blocks US, may crawl from other countries.
- Protocols: HTTP/1.1 (default) and HTTP/2 (saves resources; NO ranking boost); opt out of HTTP/2 by responding 421. FTP/FTPS rare.
- Encodings: gzip, deflate, Brotli (br).
- File size: default first 15MB for crawlers/fetchers; Googlebot for Search uses 2MB for supported files (64MB PDFs).
- HTTP caching: ETag/If-None-Match (preferred) and Last-Modified/If-Modified-Since ("Fri, 4 Sep 1998 19:15:56 GMT" format; optional Cache-Control max-age); other caching directives unsupported.
- Identify via user-agent, source IP, reverse DNS.
