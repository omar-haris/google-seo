# Web Bot Auth (experimental)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Web Bot Auth (experimental)
- IETF draft cryptographic bot authentication; Google-Agent requests partially signed as https://agent.bot.goog; keys at https://agent.bot.goog/.well-known/http-message-signatures-directory; Signature-Agent: g="https://agent.bot.goog"; verify Signature/Signature-Input (RFC 9421); always fall back to IP/rDNS/UA.
