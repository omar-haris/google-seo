# Social engineering (phishing, deceptive sites)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Social engineering (phishing, deceptive sites)
- Chrome "Deceptive site ahead" warning. Types: phishing (impersonating trusted entity), deceptive content (fake tech support, fake software updates), insufficiently labeled third-party services.
- Embedded content (ads, pop-ups, pop-unders, redirects) → policy violation for host page.
- Fix: verify SC ownership & check for suspicious new owners; check Security Issues sample URLs from outside network; remove deceptive content; audit third-party ads (rotate; mobile vs desktop via URL Inspection); request review (several days).
- Third-party services: brand of third party on every page; state relationship ("hosted by X on behalf of Y") with link.
