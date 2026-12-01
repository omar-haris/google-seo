# DNS & network errors

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## DNS & network errors
- Timeouts, connection resets, DNS errors treated like 5xx: crawling slows immediately; unreachable indexed URLs removed within DAYS.
- Debug network: firewall rules/logs (don't block Google IPs), tcpdump/Wireshark, contact host (overloaded interfaces drop packets; closed ports → RST).
- Debug DNS: firewall allowing Google DNS queries over UDP & TCP; A/CNAME records correct (dig +nocmd example.com a +noall +answer); all name servers return correct IPs; changes take up to 72 h to propagate (flush Google Public DNS cache); own DNS server healthy.
