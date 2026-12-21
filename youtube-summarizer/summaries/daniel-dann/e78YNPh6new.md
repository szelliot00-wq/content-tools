# Brevo Review (2026) - The Best Free Email API to Start With?

Video ID: `e78YNPh6new`

## Summary
This is a sponsored tutorial/review video by a creator named Daniel demonstrating how to integrate Brevo's transactional email API into a Node.js web application. The video walks through the full setup process — from account creation and DNS configuration to writing code and testing a live email delivery — using a sample app called "Tiny Habit Tracker." It argues that Brevo is a practical starting point for developers who need reliable transactional email without building infrastructure from scratch. The video is most relevant to developers adding email functionality (signups, confirmations, password resets) to their applications for the first time.

## Key insights
- **Brevo offers a free tier** with up to 300 emails per day, full API access, and no credit card required — making it accessible for early-stage projects.
- **Two connection methods are available**: REST API (direct application integration) and SMTP relay (for tools that only support that protocol). Both are available on the free plan.
- **Domain verification requires four DNS records**: one TXT record for ownership, two DKIM records for message authentication, and one DMARC record for email authentication policy.
- **Sender verification is required**: Brevo sends a confirmation email to the sender address you configure before it can be used.
- **API keys should be stored in `.env` files**, not hardcoded in source files — the video explicitly shows this as a best practice.
- **The core integration is a single POST request** to Brevo's `v3/smtp/email` endpoint, with the API key in the auth header and sender/recipient/subject/body in the JSON payload.
- **Transactional logs** in the Brevo dashboard show delivery status and message IDs, enabling easy debugging.
- **Brevo supports email, SMS, and marketing automation** from one platform, so it doesn't need to be replaced as an app scales.
- **The video was built using Claude Code** to scaffold the application and write the integration code, with the API key intentionally excluded from the prompt for security.
- **Paid plans (Starter/Business) offer 50% off for three months** using the creator's promo code — available to new paying customers only.

## Use cases
- Developers adding **user registration confirmation emails** to a new web app.
- Teams needing **password reset or notification emails** without building a custom mail server.
- Solo developers or startups who want **transactional email on a zero-cost budget** to start (up to 300/day free).
- Projects that anticipate **growth beyond email** and want a single platform for SMS and automation later.
- Developers who want a **simple, documented REST API** rather than managing SMTP configuration themselves.
- Anyone migrating away from DIY email delivery who wants **delivery status visibility** via dashboards and logs.

## Patterns & frameworks
- **Transactional Email Pattern**: Send a message automatically when a user performs a specific action (register, reset password, etc.). The app triggers one API call; the email provider handles delivery, authentication, and logging. This decouples email logic from application logic.
- **Environment Variable Security Pattern**: API keys and sender credentials are stored in `.env` files rather than source code, preventing accidental credential exposure in version control.
- **Domain Authentication Stack (TXT + DKIM + DMARC)**: A three-layer DNS configuration pattern that establishes domain ownership (TXT), cryptographically signs outgoing mail (DKIM), and declares a policy for handling failures (DMARC). Required by modern email providers to avoid spam filtering.
- **Start Free, Scale Later**: A product adoption pattern where the free tier handles early-stage needs (300 emails/day, no card), and paid plans unlock volume and features only when the app grows — reducing upfront commitment risk.