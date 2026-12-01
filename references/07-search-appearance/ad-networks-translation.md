# Ad networks & translation

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Ad networks & translation
- Translated pages served from *.translate.goog proxy; ad networks relying on source URL must decode hostname (strip .translate.goog; _x_tr_enc encoding list; _x_tr_hp prefix; handle 1-/0- prefixes; single hyphen → dot; double hyphen → hyphen; IDN → xn--) and remove _x_tr_* params.
