# macOS Golden Gate appears to send analytics despite Share Mac Analytics disabled

Source: https://lapcatsoftware.com/articles/2026/12/3.html

## Summary
The author discovered that macOS Golden Gate (the new macOS release) appears to send analytics data to Apple via the `SubmitDiagInfo` process even when "Share Mac Analytics" is disabled in System Settings. This was detected using Little Snitch version 7, a network monitoring tool, which showed outbound connections to `radarsubmissions.apple.com` occurring multiple times — including when the Mac mini simply woke from sleep, not just after a crash report was manually submitted.

## Key takeaways
- The `SubmitDiagInfo` process on macOS Golden Gate made multiple unsolicited connections to `radarsubmissions.apple.com`, Apple's analytics endpoint, despite the user having disabled all Analytics & Improvements settings.
- On the previous macOS (Sequoia), `SubmitDiagInfo` only connected when a user manually clicked "submit" on a crash report dialog — the Golden Gate behavior appears to be a regression or new behavior.
- The issue was caught using Little Snitch 7, a third-party firewall/network monitor; without such a tool, users would have no visibility into these connections.
- Waking from sleep was sufficient to trigger an unsolicited analytics connection, with no crash or user interaction required.
- The author received a free Little Snitch 7 license for testing but was not paid or prompted to write about this finding.