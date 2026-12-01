# Security Policy

`product-shaper` takes the security, reliability, and safety of autonomous AI agent workflows seriously. As a tool designed to shape product bets and audit specifications, ensuring zero malicious prompt injection, zero path traversal, and zero secret exposure is paramount.

---

## Supported Versions

Security updates are actively maintained for the following versions:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `1.0.x` (main) | :white_check_mark: | Active release branch |
| `< 1.0` | :x: | Unsupported prototype snapshots |

---

## Reporting a Vulnerability

If you discover a security vulnerability, prompt injection vector, or code execution flaw within `product-shaper`:

**Please DO NOT open a public GitHub issue.** Public issues disclose vulnerabilities before a patch can be deployed.

Instead, please report security concerns via:
1. **GitHub Private Vulnerability Reporting:** Navigate to the **Security** tab of the repository and select **Report a vulnerability**.
2. **Security Contact:** Email security concerns directly to `security@agent-skills.org`.

### What to Include in Your Report

To help us triage and resolve the issue quickly, please provide:
- Description of the vulnerability or security flaw.
- Step-by-step instructions or minimal reproducible test case (e.g. malformed pitch or malicious command argument).
- Potential impact (e.g., arbitrary code execution in agent sandbox, filesystem boundary escape, credential leakage).
- Affected environment, Python version, OS, and agent harness (e.g., Antigravity, Claude Code, Codex).
- Proposed fix or mitigation, if available.

### Response Timelines & SLA

- **Initial Acknowledgment:** Within 48 hours of report submission.
- **Triage & Severity Assessment:** Within 5 business days.
- **Patch & Advisory Release:** Coordinated with the reporter before public disclosure.

---

## Security Architecture & Threat Model

`product-shaper` operates under strict security boundaries:
1. **Zero External Dependencies:** `audit_pitch_scope.py` relies exclusively on the Python standard library, eliminating third-party supply chain risks and malicious pip dependencies.
2. **Deterministic Read-Only Audits:** Specification audits analyze markdown and text files using AST parsing and path normalization without executing arbitrary external shell scripts.
3. **No Network Telemetry:** `product-shaper` transmits zero telemetry, code excerpts, or telemetry tokens to external servers.
4. **Zero Secrets Logging:** Scanners actively flag credential patterns, private keys, and `.env*` files before commits or betting reviews.
