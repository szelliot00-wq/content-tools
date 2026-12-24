# VIP passports exposed, DoorDash hacked and NemesIIS spreads

Video ID: `g51aR_1GHM0`

## Summary
This episode of IBM's Security Intelligence podcast covers three major cybersecurity stories: the NemesIIS vulnerability actively exploiting unpatched Windows/IIS servers, a researcher's discovery of passport and border control system flaws exposing data for world leaders across six countries, and a 273-million-record DoorDash data breach. Host Patrick Lucas Austin is joined by panelists Nikki Robinson, Giacomo Casoni, and Curtis Pitts, who draw practical defensive lessons from each incident.

## Key insights
- **Patch immediately or assume compromise.** Security researcher Will Dormann stated that any ASP.NET server not patched by December 8th should be treated as already compromised — 100% reliable exploit code was publicly available.
- **Network segmentation is essential for internet-facing assets.** Because web servers are inherently exposed, defenders should assume eventual breach and limit lateral movement through proper segmentation and layered controls.
- **AI-powered attack tools move fast but are loud.** Agentic penetration frameworks are noisy and don't bother covering their tracks — the challenge for defenders is not detection but containing the blast radius at machine speed.
- **Classic vulnerabilities, not zero-days, caused the passport breach.** The researcher found standard web and API bugs across border systems in six countries (Ethiopia, Fiji, Ghana, Nigeria, Sri Lanka, Zambia) with no AI assistance, exposing passports of figures including Meghan Markle and Sam Altman.
- **Smaller nations are an overlooked attack surface.** These countries handle the same sensitive traveler data as major powers but lack the budget and staffing to defend it adequately.
- **Overpermissioned AI agents are a critical risk.** The Nigerian border system's AI assistant was abused to download visas because the agent had excessive access and no guardrails — a pattern Nikki Robinson called widespread given the rush to deploy AI.
- **Data minimization is the best long-term defense.** The DoorDash breach (273M records) reignited the argument that companies should stop storing data they don't need — addresses, in particular, serve convenience but create liability.
- **Bringing in third-party incident responders is responsible, not shameful.** An outside firm provides fresh eyes unclouded by familiarity with the compromised environment and signals transparency to customers.
- **Business continuity and security patching are on a collision course.** The panel identified an unsolved industry problem: maintenance windows and patch cycles conflict with modern business SLAs, requiring more agile, resilient infrastructure that can go offline and reconcile data seamlessly.
- **Resiliency over perfect prevention.** The realistic posture is to expect systems to be breached and invest in infrastructure that can be rebuilt within minutes rather than days.