# Standardized 5-Part Shape Up Pitch & Betting Table Schema

Every non-trivial engineering bet MUST be submitted to the Betting Table using this standardized **5-Part Pitch** format. Unshaped tickets, feature wishlists, and unbounded PRDs are automatically rejected.

---

## 1. Standard 5-Part Shape Up Pitch (Markdown Template)

```markdown
# Pitch: [PITCH-XXX] — [Short Outcome-Oriented Title]

| Metadata | Value |
| :--- | :--- |
| **Shaper / Owner** | `[Name / Role]` |
| **OST Desired Outcome** | `[Quantitative target metric, e.g., Lift D14 activation 22% -> 35%]` |
| **Strategic Moat Tag** | `[ ] Strategic Moat (DHM >= 4)` / `[ ] [PARITY / MAINTENANCE]` |
| **7 Powers Lever** | `[Network Economies / Switching Costs / Scale / Counter-Positioning / Cornered Resource / Branding / Process / None]` |
| **Cagan 4-Risk Scores** | Value: `[1-5]` \| Usability: `[1-5]` \| Feasibility: `[1-5]` \| Viability: `[1-5]` |
| **Betting Status** | `[ ] Shaping` / `[ ] Ready for Betting` / `[ ] Bet Approved` / `[ ] Shipped` / `[ ] Circuit Breaker Tripped` |

---

### 1. Problem
*Describe raw, observable customer pain with concrete context and baseline evidence. Do NOT smuggle a disguised solution into this section.*
- **Target Customer & Context:** `[Who experiences this pain and during what exact workflow?]`
- **Observed Pain & Baseline Evidence:** `[Support tickets, cohort drop-off data, interview quotes]`
- **Why Now / Cost of Inaction:** `[What happens to our Desired Outcome if we do nothing?]`
- **Alternative Solutions Considered (OST Rule of 3):**
  1. `[Candidate A — why rejected]`
  2. `[Candidate B — why rejected]`
  3. `[Candidate C — selected for shaping below]`

### 2. Appetite
*Fixed Time, Variable Scope. Declare what this problem is worth—never an engineering estimate.*
- **Batch Class:** `[ ] Small Batch (1--2 weeks)` / `[ ] Big Batch (4--6 weeks)`
- **Exact Time Budget:** `[e.g., 2 weeks (10 business days)]`
- **Team Allocation:** `[e.g., 1 Senior Engineer + 0.5 Designer]`
- **Circuit Breaker Date (Hard Kill Switch):** `[YYYY-MM-DD]`

### 3. Solution (Breadboard & Core Concept)
*Define Places, Affordances, and Connections at the right level of abstraction. Zero pixel-level Figma mocks.*

```text
[Place 1] -> (Affordance / Action) -> [Place 2]
[Place 2] -> (Affordance / Action) -> [Place 3]
```

- **Key Architectural & Data Decisions:** `[Minimal storage, API boundaries, telemetry events required]`
- **Fat-Marker Structural Notes (if spatial layout matters):** `[High-level region grouping only]`
- **4-Risk Clearance Evidence:** `[Link to Assumption Test results / legal or feasibility sign-off]`

### 4. Rabbit Holes
*Explicitly map technical quicksand, third-party dependencies, migrations, and edge-case traps—with pre-baked patches.*

| # | Rabbit Hole / Technical Hazard | Why It Could Blow the Appetite | Pre-Baked Patch / Fallback |
| :---: | :--- | :--- | :--- |
| 1 | `[e.g., Large CSV files timing out HTTP request]` | `[Requires async queue, worker infra, progress polling]` | `[Enforce strict 5MB / 2,000-row synchronous cap with clear inline split instructions]` |
| 2 | `[e.g., Third-party webhook downtime]` | `[Silent sync drift and complex retry state machine]` | `[Log failed payload to dead-letter table + manual retry button; defer automated exponential backoff]` |

### 5. No-Gos (Explicit Out-of-Scope Boundaries)
*Deliberate omissions that protect the appetite. Engineering is explicitly forbidden from building these during this cycle:*
- **NO** `[e.g., Multi-file batch uploads or Excel .xlsx parsing — UTF-8 CSV only]`
- **NO** `[e.g., Custom role-based import permissions — Workspace Admin only]`
- **NO** `[e.g., Undo/rollback UI — admins delete imported batch via existing bulk delete]`
- **NO** `[e.g., Custom saved field-mapping templates]`

---

### Circuit Breaker & Scope-Hammering Contract
- **Hill Chart Midpoint Check:** `[YYYY-MM-DD — all core flows must be at Top of Hill (unknowns retired)]`
- **Ordered Scope-Hammering Cut List (`~` items cut first if behind at midpoint):**
  1. `~` `[First nice-to-have cut]`
  2. `~` `[Second nice-to-have cut]`
- **Default Kill Condition:** If core breadboard flow is not deployed to production by `[YYYY-MM-DD]`, work halts automatically; no silent cycle rollover permitted.
```

---

## 2. Pitch Data Contract & Betting Table Fields

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `pitch_id` | String | Yes | Unique identifier, e.g. `PITCH-014` |
| `title` | String | Yes | Outcome-oriented pitch title (5-120 chars) |
| `owner` | String | Yes | Primary architect or shaper responsible for bet |
| `ost_desired_outcome` | String | Yes | Quantitative behavioral target metric |
| `strategic_moat` | Object | Yes | DHM scores, classification, and 7 Powers levers |
| `four_risks` | Object | Yes | 1-5 scores and evidence for Value, Usability, Feasibility, Viability |
| `problem` | Object | Yes | Customer context, observed pain, and alternatives considered |
| `appetite` | Object | Yes | Batch class (small/big), duration in weeks, team allocation |
| `solution` | Object | Yes | Breadboard flows and fat-marker notes |
| `rabbit_holes` | Array | Yes | Array of hazards and pre-baked patches |
| `no_gos` | Array | Yes | Array of explicit non-goals (minimum 2 entries) |
| `circuit_breaker` | Object | Yes | Hard stop date, midpoint check date, and scope cut order |
| `status` | String | Yes | Status: `shaping`, `ready_for_betting`, `bet_approved`, `shipped` |

---

## 3. Concrete Shaped Pitch Example

```json
{
  "pitch_id": "PITCH-014",
  "title": "Shareable Read-Only Audit Snapshots for External Reviewers",
  "owner": "head-of-product-architecture",
  "ost_desired_outcome": "Increase Day-14 multi-user workspace activation from 24% to 38%",
  "strategic_moat": {
    "dhm_scores": {
      "delight": 2,
      "hard_to_copy": 1,
      "margin_enhancing": 2
    },
    "dhm_total": 5,
    "classification": "strategic_moat",
    "seven_powers": ["network_economies", "switching_costs"]
  },
  "four_risks": {
    "value": {
      "score": 2,
      "evidence": "68% of interviewed team leads currently export broken PDFs to share reports."
    },
    "usability": {
      "score": 2,
      "evidence": "Clickable breadboard test with 6 users achieved 100% completion under 20 seconds."
    },
    "feasibility": {
      "score": 2,
      "evidence": "Uses signed immutable JSON snapshot stored in existing object store; zero schema migrations."
    },
    "business_viability": {
      "score": 2,
      "evidence": "Security approved 14-day expiring signed tokens with explicit revoke button."
    }
  },
  "problem": {
    "customer_context": "Team leads reviewing sprint health must share snapshots with external clients.",
    "observed_pain": "Current seat-gated access forces leads to screenshot tables, breaking trust.",
    "baseline_evidence": "Cohort W44-W47 shows 76% of new workspaces remain single-player at Day 14.",
    "alternatives_considered": [
      "Full guest RBAC system (rejected: 6+ week feasibility rabbit hole)",
      "Scheduled PDF email digest (rejected: static output fails interactive drill-down)"
    ]
  },
  "appetite": {
    "batch_class": "small_batch",
    "duration_weeks": 2,
    "team_allocation": "1 Senior Full-Stack Engineer + 0.5 Product Designer"
  },
  "solution": {
    "breadboard_flows": [
      "[Report View] -> (Click Share Snapshot) -> [Share Link Popover]",
      "[Share Link Popover] -> (Copy URL) -> [Clipboard Confirmation]",
      "[Share Link Popover] -> (Click Revoke Link) -> [Revoked Confirmation]",
      "[External Browser] -> (Open Signed URL) -> [Read-Only Snapshot View] -> (Click Create Free Workspace) -> [Signup Flow]"
    ],
    "fat_marker_notes": "Reuse existing report layout inside a clean read-only chrome bar containing snapshot timestamp and single signup CTA."
  },
  "rabbit_holes": [
    {
      "hazard": "Live data sync on shared links leaking private post-share edits",
      "patch": "Freeze an immutable point-in-time JSON snapshot at share creation; zero live DB queries on public route."
    },
    {
      "hazard": "Search engine indexing of confidential client snapshots",
      "patch": "Inject X-Robots-Tag: noindex, nofollow header and unguessable 256-bit signed tokens."
    }
  ],
  "no_gos": [
    "No per-section redaction or field-level ACLs",
    "No custom expiration pickers (fixed 14-day TTL)",
    "No password-protected links or email-domain allowlists",
    "No commenting or annotations on snapshots"
  ],
  "circuit_breaker": {
    "hard_stop_date": "2026-12-14",
    "midpoint_check_date": "2026-12-07",
    "scope_hammer_cut_order": [
      "~ Snapshot view counter badge inside Share Link Popover",
      "~ Custom OpenGraph social preview image"
    ],
    "auto_kill_enabled": true
  },
  "status": "ready_for_betting"
}
```
