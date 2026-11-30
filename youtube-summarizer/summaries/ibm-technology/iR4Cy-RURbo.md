# Why AI Agents Need Sandboxes for Security & Access Control

Video ID: `iR4Cy-RURbo`

## Summary
The video introduces Open-Shell, an open-source Nvidia project that sandboxes agentic AI systems to prevent security risks from prompt injection and credential leakage. It explains how autonomous agents with broad system access (email, files, internet) are vulnerable to malicious instructions hidden in content they process. Open-Shell addresses this through a three-part architecture — a policy-governed sandbox, an in-sandbox supervisor, and a control-plane gateway — that restricts where agents can go and ensures they never hold real credentials.

## Key insights
- **Agentic systems are non-deterministic attack surfaces**: Because agents read and act on everything they encounter, a hidden instruction in a PDF or webpage (prompt injection) can cause real harm in production environments.
- **Default-deny network policy stops exfiltration at the source**: Open-Shell's sandbox blocks all outbound traffic not explicitly allowed by policy, so even a successfully injected command to exfiltrate credentials is stopped if the destination isn't whitelisted.
- **Credential abstraction prevents leakage even to allowed destinations**: Agents only ever see placeholder tokens; the real secret is swapped in at request time and only for the specific bound endpoint, so the agent literally cannot leak what it never possessed.
- **Per-process network rules enable fine-grained tool control**: Policy rules can target the specific program making a connection (e.g., allow GitHub CLI to reach GitHub API while blocking a rogue Python script to the same host).
- **The supervisor/gateway split separates enforcement from configuration**: The supervisor inside the sandbox enforces policy; the gateway outside defines and distributes it, keeping the control plane outside the blast radius of a compromised agent.
- **Live policy updates (with limits)**: Network egress policy can be updated without restarting the sandbox, but file system and process restrictions are locked at start time and require a restart to change.
- **Pluggable compute backends**: The same workflow supports Docker, Podman, Kubernetes, and MicroVM runtimes, making Open-Shell portable from a developer laptop to an OpenShift cluster.