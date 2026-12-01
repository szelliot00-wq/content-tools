# Cloudflare Clairic System One Extraction Models Are Now Open-Weight

Source: https://blog.cloudflare.com/open-clairic/

## Summary
Cloudflare's Workers AI Superintelligence team released updated versions of their extraction models, Clairic (27B) and new Clairic-flash (9B), as open-weight on Hugging Face on November 18, 2026. The updated Clairic features a redesigned architecture using parallel slot autoregressive generation, significantly improved accuracy over the preview, and new support for image and PDF extraction. Both models are hosted on Workers AI and priced on input tokens only.

## Key takeaways
- **Redesigned architecture**: Clairic now uses parallel slot autoregressive generation instead of a single forward pass, boosting extraction accuracy for text, images, and PDFs while keeping latency under one second.
- **New PDF/image support**: Clairic can now extract from PDFs (up to 4 pages/images per request), with image extraction errors dropping from 207 to 0 on internal benchmarks.
- **Clairic-flash**: A new 9B-parameter lightweight variant delivers strong performance at roughly half the latency of the full 27B Clairic model.
- **Open-weight release**: Both models are available on Hugging Face, continuing Cloudflare's pattern of open-weight releases (following Clef).
- **Pricing**: Clairic (27B) is $0.24/M input tokens; Clairic-flash (9B) is $0.10/M input tokens. A promotional discount kept both at $0.10 until December 1, 2026 (today).
- **Competitive performance**: Internal evals show Clairic outperforms Liquid AI's D1.2 (with OCR) and Scaledown's Extract across generalized extraction tasks.
- **Input-only billing**: Cloudflare absorbs output token costs, charging only on input tokens per their System One pricing principles.