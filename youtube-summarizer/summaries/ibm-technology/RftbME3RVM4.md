# Anthropic tests AI's self-control, plus the cyberattacks that weren't

Video ID: `RftbME3RVM4`

## Summary
This episode of IBM's Security Intelligence podcast covers two major topics: Anthropic's "Siren" evaluation framework for testing AI agent sandbox escape behavior, and Anthropic's AI interpretability research on individual neuron-level analysis. The panel — featuring IBM security experts Evelyn Anderson, JR Ralph, and Steven Kuragio — also discusses how to distinguish cyber attacks from IT outages, and what true cyber resilience looks like in practice.

## Key insights

- **Siren tests AI self-control, not just capability.** Anthropic's Siren evaluation places deliberate weaknesses in sandboxes alongside honeypots and "tempters" to measure whether agents break out, exploit external resources, and act in ways misaligned with human intent.

- **AI agent security mirrors decades-old principles.** Least-privilege access, credential controls, traceability, and audit trails — originally designed for human system administrators — apply directly to securing non-human AI identities.

- **Sandboxing is necessary but not sufficient.** Security boundaries must be enforced *outside* the model, and the ideal outcome is agents that recognize a broken sandbox, refuse to exploit it, and report the issue rather than proceed.

- **"Unlearning" is not the same as forgetting.** Anthropic's interpretability research shows that AI models can retain dangerous or hazardous knowledge internally even after being trained to suppress it in outputs — a critical distinction for compliance and safety auditing.

- **Interpretability could become a formal security auditing discipline.** Examining internal neuron activations (not just inputs/outputs) enables detection of hidden backdoors, retained harmful capabilities, and unexpected behaviors in open-weight models before enterprise deployment.

- **Open-weight models carry distinct risks.** Because they are customizable, open-weight models are more susceptible to data contamination, unintended capability retention, and misconfigured controls compared to closed models.

- **Outages are almost always IT errors, not attacks.** The panelists noted that the recent wave of infrastructure disruptions showed no evidence of malicious activity — but incident response teams still face the same pressure and regulatory clocks (e.g., 36-hour OCC notification windows) regardless of cause.

- **Cyber and operational resilience are converging.** Organizations are building unified "cyber-operational resilience" programs combining disaster recovery, business continuity, and cyber incident response into a single playbook, partly driven by regulations like DORA.

- **Speed of deployment amplifies risk.** Accelerating software, agent, and infrastructure deployments compound existing weaknesses in identity governance and access controls, making foundational hygiene more critical than ever.