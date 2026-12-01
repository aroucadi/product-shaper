# Product Shaper Repository Specification (`.agents/skill-spec.md`)

> Drop this file into the root `.agents/` directory of any open-source agent skill repository. The `skill-forge` skill and `audit_skill_repo.py --generate-launch-kit` read this file to stay aligned on bottleneck framing, harness targets, verification scripts, and launch assets.

---

## 1. Repository Identity & Bottleneck

- **Repository Name:** `product-shaper`
- **GitHub URL:** `https://github.com/agent-skills/product-shaper`
- **License:** `[x] MIT` | `[ ] Apache-2.0`
- **Primary Bottleneck:** Agile Feature Factory waste and unbounded backlogs causing teams to write thousands of lines of unshaped code for low-conviction features with fatal product risks
- **Before vs. After Proof:**
  - *Before:* Unbounded roadmaps, premature pixel mockups, unpatched technical rabbit holes, missing appetite boundaries, zero risk retirement
  - *After:* Fixed Time Variable Scope, 5-part Shape Up pitches with breadboard flows, Cagan 4-Risk scoring, hard No-Gos, and automatic Circuit Breakers
- **Known Limitations:** Operates on product pitches, PRDs, specs, and roadmaps; does not generate production application code.

---

## 2. Target Harnesses & Installation Contract

*Rule: Every checked harness MUST work via a single copy-paste install command (<= 60 seconds).*

- [x] **Google Antigravity** (`~/.gemini/config/skills/product-shaper/`)
- [x] **Claude Code** (`~/.claude/skills/product-shaper/`)
- [x] **Gemini CLI** (`~/.gemini/skills/product-shaper/`)
- [x] **Cursor** (`.cursor/skills/product-shaper/`)
- [x] **Windsurf** (`.windsurf/skills/product-shaper/`)
- [x] **OpenAI Codex CLI** (`.agents/skills/product-shaper/`)

---

## 3. Curated Skill Inventory (Target: 1--5 Skills)

| Skill Name (`kebab-case`) | Trigger Keywords / User Intents | Deterministic Script (`scripts/`) | Expected Output & Exit Codes | Line Budget (`< 500`) |
| :--- | :--- | :--- | :--- | :---: |
| `product-shaper` | `shape product bet`, `Shape Up pitch`, `audit PRD`, `Cagan 4 risks`, `scope hammer` | `scripts/audit_pitch_scope.py` | `table/json` (`0` clean, `1` smells, `2` error) | `< 200` |

---

## 4. Packaging & Visual Proof Checklist

- [x] **Top-Fold `README.md`:** Plain value prop (Line 1) -> 15--30s GIF/MP4 (Line 2) -> 1-line install (Line 3) -> Trigger-to-Output matrix (Line 4)
- [x] **Reproducible Terminal Demo:** `assets/demo.tape` (`vhs`) tested and rendered (`assets/demo.gif` + `assets/demo.mp4`)
- [x] **Zero-Dependency Verification:** All scripts run on Python 3 stdlib or POSIX sh only
- [x] **Hygiene Files:** `LICENSE`, `CONTRIBUTING.md`, and custom `1280x640` GitHub Social Preview uploaded
- [x] **GitHub Topics Configured:** `agent-skills`, `shape-up`, `product-management`, `claude-code`, `gemini-cli`, `cursor-skills`, `ai-agents`, `open-source`
- [x] **Clean Audit Gate:** `python3 scripts/audit_pitch_scope.py .agents/product-pitch.md --format table` exits `0`

---

## 5. Launch Campaign Plan (5--7 Day Window)

- **Target Launch Date (Day 1 — Show HN):** `2026-12-05`
- **Primary Subreddits (Days 2--4):** `r/ProductManagement, r/ClaudeAI, r/LocalLLaMA, r/startups`
- **X / Twitter Demo Clip Duration:** `20` seconds (native MP4 in Post 1, repo link in Reply 1)
- **Target Aggregator PRs (Days 5--7):**
  - [x] `VoltAgent/awesome-agent-skills`
  - [x] `heilcheng/awesome-agent-skills`
  - [x] `ComposioHQ/awesome-claude-skills`
  - [x] `travisvn/awesome-claude-skills`
- **48-Hour Patch Commitment (`v0.1.1`):** `2026-12-09 (Triage Day 1-3 feedback and ship fast fixes)`
