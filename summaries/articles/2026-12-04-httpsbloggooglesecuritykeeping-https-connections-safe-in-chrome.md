# Keeping HTTPS Connections Safe in Chrome

Source: https://blog.google/security/keeping-https-connections-safe-in-chrome/

## Summary
Chrome is accelerating its push toward post-quantum cryptography (PQC) by deprecating trust in Certification Authority keys using ECDSA P-256. Starting March 15, 2027, Chrome will display a full-page warning for sites whose TLS certificates chain to a P-256 CA, requiring website operators to obtain new certificates from compliant CAs. Chrome is also advancing support for Merkle Tree Certificates to enable full post-quantum authentication across the web.

## Key takeaways
- **Deadline: March 15, 2027** — Chrome will stop trusting CA keys using ECDSA P-256 (secp256r1); affected sites will show a full-page interstitial to users.
- **Action required for website operators** — Check if any certificate in your chain uses an ECDSA P-256 CA key; if so, work with your CA or hosting provider to replace it before the deadline.
- **Recommended migration path** — Move server keys away from ECDSA P-256 and adopt hybrid ML-KEM key agreement (X25519MLKEM768) to defend against emerging (quantum) attacks.
- **Merkle Tree Certificates (MTCs) are coming** — Chrome and other major browsers are adding MTC support to enable full post-quantum authentication; CA availability is expected early 2027.
- **Broader PQC push** — This is part of Chrome's long-running effort to shift the web ecosystem toward post-quantum cryptography at an accelerated pace.