# NSA, NIST, and post-quantum cryptography

Source: https://blog.cr.yp.to/20220805-nsa.html

## Summary
This 2022 blog post by cryptographer Daniel J. Bernstein announces a FOIA lawsuit against the U.S. government over NIST's post-quantum cryptography (PQC) standardization process. The post draws parallels between NSA's historically documented sabotage of DES (key size reduction) and DSA (weak parameters), and NSA's involvement in the Dual EC backdoor scandal, arguing these precedents justify deep skepticism about NSA's influence over the ongoing NIST PQC competition. Bernstein contends that NSA's posture toward the PQC process — including pressure toward specific lattice-based algorithms — may reflect a similar pattern of deliberate weakening.

## Key takeaways
- **NSA has a documented history of sabotaging cryptographic standards**: It weakened DES by reducing the key to 56 bits, designed DSA with a flawed 512-bit key, and inserted the Dual EC backdoor into an NIST-standardized random number generator.
- **The Dual EC backdoor was deliberately obscured**: NSA used fake mathematical justifications (truncation framed as a performance tradeoff) to prevent people from removing the bits that made the backdoor exploitable.
- **NIST's independence from NSA is disputed**: NIST has claimed sole decision-making authority, but internal communications and historical patterns suggest significant NSA influence over standardization outcomes.
- **Post-quantum algorithm security has weakened since submission**: Most NISTPQC submissions have less security against publicly known attacks today than when submitted in 2017, raising concerns about undisclosed attack research within intelligence agencies.
- **France's ANSSI recommends hybrid/gradual PQC transition**; NSA, by contrast, discourages hybrid approaches — a divergence Bernstein views as suspicious.
- **The lawsuit seeks FOIA records** to expose the nature of NSA's communications with NIST during the PQC standardization process, following a prior lawsuit Bernstein filed against the U.S. government.