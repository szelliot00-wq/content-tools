# 42% of websites that accepted "Reject all" still loaded trackers

Source: https://opendingo.com/research/2026-11-popular-websites

## Summary
OpenDingo scanned 40,215 EU-visited websites in November–December 2026, testing whether "Reject all" cookie banner clicks actually stopped tracking. On 42% of the 9,260 sites where the rejection was confirmed to work, well-known trackers like Google Analytics, Meta Pixel, and HubSpot kept loading anyway. The study also found widespread security issues, including outdated JavaScript libraries and missing basic security headers.

## Key takeaways
- **42% of sites ignored "Reject all"**: On sites where the button click was confirmed, trackers continued loading on nearly 2 in 5.
- **Half of all sites tracked before consent**: 50% loaded known trackers before the visitor made any choice — including 59.5% of sites that showed a banner.
- **HubSpot and Microsoft Clarity were the worst offenders**: When these services had loaded before the click, they loaded again after "Reject all" on 87% and 79% of those sites respectively.
- **EU-registered domains behaved better**: Sites with EU/EEA country endings kept tracking after rejection 34% of the time, versus 44% for .com sites.
- **1 in 8 sites used an exploited jQuery vulnerability**: 12.5% ran jQuery older than 3.5, which has CVE-2020-11023 — a cross-site scripting flaw on the CISA known-exploited list.
- **Security headers are broadly neglected**: 97% lacked a meaningful Content Security Policy, and 48% had no HSTS.
- **Nearly half got a D or F grade**: 48% of all sites scored D or F on OpenDingo's report card; only 1 in 4 earned an A or B.