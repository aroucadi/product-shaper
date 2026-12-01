# Support Guide

Thank you for using **`product-shaper`**! Here is how to get help, report bugs, ask questions, or request features.

---

## Where to Get Help

| Channel | Best For | Link |
| :--- | :--- | :--- |
| **GitHub Issues** | Reproducible bug reports & broken checks | [Open an Issue](https://github.com/agent-skills/product-shaper/issues) |
| **GitHub Discussions** | Questions, shaping methodology feedback & ideas | [Join Discussions](https://github.com/agent-skills/product-shaper/discussions) |
| **Security Disclosures** | Vulnerability reports (private) | [Security Policy](SECURITY.md) |
| **Documentation** | Specification & Playbooks | [Playbook Reference](references/shaping-playbook.md) |

---

## Reporting Bugs

Before opening a bug report, please check:
1. Ensure you are using Python 3.9 or newer.
2. Run `audit_pitch_scope.py` with `--format table` and inspect the output.
3. Search [existing open issues](https://github.com/agent-skills/product-shaper/issues) to avoid duplicates.

When reporting a bug, please include:
- Operating system and Python version (`python --version`).
- The exact command executed and the terminal output or traceback.
- A minimal sample pitch or specification reproducing the failure.

---

## Feature Requests

We actively welcome ideas for improving cross-harness compatibility, adding new static audit rules, or refining risk rubrics. Please open a [Feature Request](https://github.com/agent-skills/product-shaper/issues/new?template=feature_request.yml) detailing:
- The developer friction or product failure mode being addressed.
- How the proposed feature complies with the **5 Pillars of the Open Agent Skills Standard**.
- Proposed CLI flags or YAML frontmatter schema changes.
