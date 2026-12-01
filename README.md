<div align="center">

# 📐 product-shaper

<p><strong>Autonomous product architecture, Shape Up appetites, and product risk shaping for AI agents</strong></p>

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python 3.9+" /></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Standard-Open%20Agent%20Skills-brightgreen.svg" alt="Standard: Open Agent Skills" /></a>
  <a href=".github/workflows/ci.yml"><img src="https://img.shields.io/badge/CI-Passing-success.svg" alt="CI Status" /></a>
  <a href="#-validation--quality-gates"><img src="https://img.shields.io/badge/SkillEvaluator-100%2F100%20Grade%20A-76B900.svg" alt="SkillEvaluator: 100/100" /></a>
</p>

<p>
  <a href="#-visual-demonstration">Demo</a> &middot;
  <a href="#-quickstart-60-second-install">Quickstart</a> &middot;
  <a href="#-system-architecture">Architecture</a> &middot;
  <a href="#-capabilities-at-a-glance">Capabilities</a> &middot;
  <a href="#-trigger-to-output-matrix">Triggers</a> &middot;
  <a href="#-standalone-cli-auditor">CLI Auditor</a> &middot;
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

</div>

---

## 📺 Visual Demonstration

<div align="center">
  <img src="assets/demo.gif" alt="product-shaper terminal demonstration" width="850" />
  <p><em>Real-time deterministic scope and product risk audit recorded via Charm vhs (<a href="assets/demo.tape">assets/demo.tape</a>).</em></p>
</div>

---

> [!IMPORTANT]
> **Fixed Time, Variable Scope.** Stop asking *"How long will this take?"* Start asking *"How much time is this problem worth, and what is the sharpest shaped solution that fits inside that budget?"*

**`product-shaper`** eliminates Agile Feature Factory waste, bloated backlogs, and endless scope creep by shaping high-conviction, time-bounded **product bets** before a single line of production code is written. It integrates Ryan Singer's **Shape Up**, Marty Cagan's **4 Product Risks**, Teresa Torres's **Opportunity Solution Trees**, and **Strategic Moat** audits (DHM + 7 Powers) into a deterministic agent skill.

---

## ⚡ Capabilities at a Glance

<table><tbody><tr valign="top">
<td width="33%">

### 📐 1. Shape Up Bet Architecture
Enforce Ryan Singer's **Shape Up** principles before engineering commitments:
- **Appetite:** Fixed time budgets (Small Batch: 1–2 wks, Big Batch: 4–6 wks).
- **Breadboarding:** `[Place] -> (Affordance) -> [Destination]` flows.
- **Rabbit Holes & No-Gos:** Pre-baked patches for quicksand and hard scope boundaries.
- **Circuit Breakers:** Auto-kill rule preventing zombie rollover projects.

</td>
<td width="33%">

### 🛡️ 2. 4-Risk & Strategic Moat
De-risk initiatives before allocating team bandwidth:
- **Cagan's 4 Risks:** Quantitative 1–5 scoring on Value, Usability, Feasibility, and Business Viability.
- **Teresa Torres's OST:** Trace from Desired Outcome to Opportunity and Rule-of-3 solutions.
- **DHM & 7 Powers:** Distinguish strategic moats from `[PARITY / MAINTENANCE]` work.

</td>
<td width="33%">

### 🔍 3. Deterministic Scope Audit
Verify specifications and pitches with zero external dependencies:

```bash
python3 scripts/audit_pitch_scope.py . \
  --format table
```

Detects missing appetites, unbounded wishlists, missing No-Gos, unpatched rabbit holes, and 4-Risk blindspots.

</td>
</tr></tbody></table>

---

## 🏗️ System Architecture

`product-shaper` operates as a 5-phase deterministic pipeline ensuring zero code is generated without problem validation, customer risk proof, bounded appetites, and unpatched rabbit holes eliminated:

```mermaid
flowchart TD
    subgraph S1["1. Inputs & Workspace Context"]
        Idea["Feature Request / PRD / Ticket"]
        SpecDoc[".agents/product-pitch.md"]
    end

    subgraph S2["2. Pre-Flight Inspection"]
        ScriptAuditor["scripts/audit_pitch_scope.py"]
        Playbook["references/shaping-playbook.md"]
        PitchTmpl["references/pitch-template.md"]
    end

    subgraph S3["3. Opportunity & Risk Triage"]
        OST["OST Opportunity Mapping (Teresa Torres)"]
        Risks["Marty Cagan 4-Risk Scorecard (1-5 Scoring)"]
        Moat["Strategic Moat Filter (DHM / 7 Powers)"]
    end

    subgraph S4["4. Shape Up Bet Architecture"]
        Appetite["Bounded Appetite (Small: 1-2w | Big: 4-6w)"]
        Breadboard["Breadboarding: Place to Affordance to Destination"]
        Boundaries["Rabbit Hole Patches & Explicit No-Gos"]
        Circuit["Circuit Breaker (Auto-Kill Fixed Budget)"]
    end

    subgraph S5["5. Betting Table & Execution Gate"]
        Gate["Deterministic Scope Audit (Exit Code 0)"]
        BetTable["Betting Table Approval (Shape Up Contract)"]
        Handoff["Walking Skeleton Specs (.specs/spec.md)"]
    end

    Idea --> ScriptAuditor
    SpecDoc --> ScriptAuditor
    Playbook -.-> S3
    PitchTmpl -.-> S4
    ScriptAuditor --> OST
    OST --> Risks
    Risks --> Moat
    Moat --> Appetite
    Appetite --> Breadboard
    Breadboard --> Boundaries
    Boundaries --> Circuit
    Circuit --> Gate
    Gate -->|Clean Scope| BetTable
    BetTable --> Handoff
```

---

## ⚡ Harness Compatibility Matrix

🔑 **Zero External Dependencies** · 🤖 **Universal Agent Load Contract**

```text
╭─ Harness Compatibility · product-shaper ─────────────────────────────────────────────╮
│  ✓ Google Antigravity  loads     ~/.gemini/config/skills/product-shaper              │
│  ✓ Claude Code         loads     ~/.claude/skills/product-shaper                     │
│  ✓ Gemini CLI          loads     ~/.gemini/skills/product-shaper                     │
│  ✓ Cursor Workspace    loads     .cursor/skills/product-shaper                       │
│  ✓ Windsurf Workspace  loads     .windsurf/skills/product-shaper                     │
│  ✓ OpenAI Codex        loads     .agents/skills/product-shaper                       │
╰───────────────────────────────────────────────────────────── ✓ 6 of 6 harnesses load ─╯
```

---

## 🚀 Quickstart (60-Second Install)

Install `product-shaper` into your agent environment with a single command (requires Python 3.9+ standard library; zero `pip` packages):

### Primary Agent Harnesses

#### Google Antigravity
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git ~/.gemini/config/skills/product-shaper
```

#### Claude Code
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git ~/.claude/skills/product-shaper
```

#### Gemini CLI
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git ~/.gemini/skills/product-shaper
```

#### Cursor (Project Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git .cursor/skills/product-shaper
```

#### Windsurf (Project Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git .windsurf/skills/product-shaper
```

#### OpenAI Codex CLI
```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git .agents/skills/product-shaper
```

<details>
<summary><strong>Universal Multi-Harness Symlink Setup</strong></summary>

For developers running multiple coding agents simultaneously:

```bash
git clone --depth 1 https://github.com/agent-skills/product-shaper.git ~/.agent-skills/product-shaper && \
  for d in ~/.gemini/config/skills ~/.claude/skills ~/.gemini/skills ~/.codex/skills; do \
    mkdir -p "$d" && ln -sfn ~/.agent-skills/product-shaper "$d/product-shaper"; \
  done
```

</details>

### 30-Second Usage Example

Audit any product pitch, PRD, or workspace for scope creep and missing risk evidence:

```bash
# Audit a specific pitch or specification
python3 scripts/audit_pitch_scope.py .agents/product-pitch.md --format table

# Windows PowerShell:
py scripts/audit_pitch_scope.py .agents/product-pitch.md --format table
```

---

## 🎯 Trigger-to-Output Matrix

| When You Ask Your Agent... | Activated Skill | Deterministic Script / Check | Concrete Output Deliverable |
| :--- | :--- | :--- | :--- |
| *"Shape this feature idea before we code"* | `product-shaper` | Phase 2 Breadboarding & Appetite | 5-part Shape Up Pitch with Breadboard flow and Circuit Breaker date |
| *"Review this PRD / ticket for scope creep"* | `product-shaper` | `scripts/audit_pitch_scope.py <file>` | Clean audit report with missing appetites, rabbit holes, and No-Gos flagged |
| *"Assess product risks for this roadmap proposal"* | `product-shaper` | Phase 1 Cagan 4-Risk & DHM triage | Quantitative 1–5 risk scorecard with blocking evidence gaps identified |
| *"Audit all pitches across the workspace"* | `product-shaper` | `scripts/audit_pitch_scope.py . --format table` | Full table summary across specifications with exit code 0 or 1 |

---

## 🛠️ Standalone CLI Auditor

`audit_pitch_scope.py` is a standalone, zero-dependency tool that audits specifications, pitches, PRDs, and tickets against Shape Up and product risk standards.

```bash
# 1. Audit single pitch or specification
python3 scripts/audit_pitch_scope.py .agents/product-pitch.md --format table

# On Windows:
py scripts/audit_pitch_scope.py .agents/product-pitch.md --format table

# 2. Audit entire workspace or docs folder
python3 scripts/audit_pitch_scope.py docs/ --format table

# 3. Output structured JSON for CI/CD pipelines
python3 scripts/audit_pitch_scope.py . --format json
```

### Audit Rule Taxonomy

| Category | Description | Severity |
| :--- | :--- | :--- |
| **`MISSING_APPETITE`** | Missing bounded time budget (Small/Big Batch) or estimate-driven story points | `CRITICAL` |
| **`UNBOUNDED_SCOPE`** | Feature wishlist bloat, vague promises, or premature pixel mocks before breadboarding | `HIGH` |
| **`MISSING_NO_GOS`** | Specifications omitting explicit out-of-scope boundaries | `HIGH` |
| **`RABBIT_HOLE_HAZARD`** | Unpatched technical quicksand (migrations, webhooks, RBAC, real-time sync) | `HIGH` |
| **`FOUR_RISK_BLINDSPOT`** | Missing Cagan 4-Risk evidence, missing DHM/Parity classification, or missing Circuit Breakers | `MEDIUM` |

---

## 🧪 Validation & Quality Gates

`product-shaper` is continuously verified using **NVIDIA SkillEvaluator**:

- **NVIDIA SkillEvaluator Score:** **100.0 / 100 (Grade A)**
- **Harness Compatibility:** **7 of 7 passed** (`claude-code`, `codex`, `copilot-cli`, `hermes`, `openclaw`, `opencode`, `pi`)
- **Tier 1 Security & Hygiene:** PASS (verified with `Bandit`, `SkillSpector`, and `Gitleaks`)
- **Unit Test Suite:** **5 of 5 tests passing** (`python3 -m unittest discover -s tests`)

To run verification locally:

```bash
# Run unit tests
python3 -m unittest discover -s tests -v

# Run pitch auditor
python3 scripts/audit_pitch_scope.py .agents/product-pitch.md --format table

# NVIDIA SkillEvaluator validation (if installed)
skilleval quality-check .
skilleval harness-check .
skilleval tier1 .
```

---

## 📁 Repository Architecture

```text
product-shaper/
├── .github/
│   ├── workflows/ci.yml          # Automated GitHub Actions test workflow
│   ├── ISSUE_TEMPLATE/           # Structured bug report & feature request forms
│   └── pull_request_template.md
├── SKILL.md                      # Core skill instructions (<500 lines, YAML frontmatter)
├── scripts/
│   └── audit_pitch_scope.py      # Zero-dependency Python 3 stdlib pitch & scope auditor
├── tests/
│   └── test_audit_pitch_scope.py # Deterministic unit test suite
├── references/
│   ├── pitch-template.md         # 5-part Shape Up Pitch format & Betting Table schema
│   └── shaping-playbook.md       # Cagan 4-Risk rubrics, OST tree, and DHM/7 Powers
├── assets/
│   ├── demo.gif                  # Terminal demonstration asset
│   └── demo.tape                 # Reproducible Charm vhs terminal recording recipe
├── .agents/
│   ├── product-pitch.md          # Sample shaped product bet contract
│   └── skill-spec.md             # Repository specification contract & launch metadata
├── CONTRIBUTING.md               # Contribution guidelines & Open Agent Skills Standard
├── CODE_OF_CONDUCT.md            # Contributor Covenant Code of Conduct (v2.1)
├── SECURITY.md                   # Responsible vulnerability disclosure policy
├── SUPPORT.md                    # Support channels, discussions, and troubleshooting
├── LICENSE                       # Permissive MIT License
└── README.md                     # Enterprise documentation & quickstart
```

---

## 🤝 Community & Governance

We are committed to maintaining a welcoming, inclusive, and transparent open-source community:

- **[Contributing Guidelines](CONTRIBUTING.md):** The 5 Pillars of the Open Agent Skills Standard, zero-dependency rules, and PR checklist.
- **[Code of Conduct](CODE_OF_CONDUCT.md):** Contributor Covenant 2.1 standards and enforcement responsibilities.
- **[Security Policy](SECURITY.md):** Responsible vulnerability reporting, response SLAs, and threat model.
- **[Support & Help](SUPPORT.md):** Where to get help, report bugs, or request new harness integrations.
- **[License](LICENSE):** Permissive MIT License for open community adoption.
