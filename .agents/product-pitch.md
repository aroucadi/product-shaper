# Product Shaper Workspace Context (`.agents/product-pitch.md`)

> Drop this file into the root `.agents/` directory of any repository. The `product-shaper` agent skill inspects this file before approving pitches, architectural work, or cycle bets.

---

## 1. Active Cycle & Strategic Anchor

- **Product / Repo:** `[Product Name]`
- **Cycle ID:** `[e.g., 2026-C06]`
- **Cycle Window:** `[YYYY-MM-DD]` to `[YYYY-MM-DD]` (Cooldown follows: `[YYYY-MM-DD]` to `[YYYY-MM-DD]`)
- **OST Desired Outcome:** `[Quantitative behavioral target, e.g., Increase Day-14 Activation from 24% -> 38%]`
- **Target Opportunity:** `[Concrete unmet customer pain observed in continuous discovery]`
- **Strategic Moat Verdict:**
  - **DHM Score:** Delight `[0-2]` + Hard-to-Copy `[0-2]` + Margin-Enhancing `[0-2]` = **`[0-6]`**
  - **Classification:** `[ ] Strategic Moat Bet` | `[ ] [PARITY / MAINTENANCE]`
  - **7 Powers Reinforced:** `[Network Economies / Switching Costs / Scale / Counter-Positioning / Cornered Resource / Branding / Process / None]`

---

## 2. Marty Cagan 4-Risk Gate Scorecard

*Gate Rule: Every risk must be $\le 3$ (Total $\le 10$) before betting. Any risk $\ge 4$ requires an Assumption Test first.*

| Risk Dimension | Score (1--5) | Empirical Evidence / De-Risking Proof | Gate Status |
| :--- | :---: | :--- | :---: |
| **Value Risk** | `[1-5]` | `[Behavioral data, cohort signal, or Assumption Test result]` | `[PASS / BLOCK]` |
| **Usability Risk** | `[1-5]` | `[Moderated prototype test completion rate or established pattern]` | `[PASS / BLOCK]` |
| **Feasibility Risk** | `[1-5]` | `[Architecture spike confirmation; fits within Appetite]` | `[PASS / BLOCK]` |
| **Business Viability Risk** | `[1-5]` | `[Legal, security, pricing, compliance, and GTM sign-off]` | `[PASS / BLOCK]` |

---

## 3. Active Shaped Bet (5-Part Shape Up Pitch)

- **Pitch ID:** `[PITCH-001]`
- **Title:** `[Outcome-Oriented Bet Title]`
- **Status:** `[ ] Shaping` | `[ ] Ready for Betting` | `[ ] Bet Approved (In Flight)` | `[ ] Shipped` | `[ ] Circuit Breaker Tripped`

### 3.1 Problem
- **Customer & Context:** `[Who faces this pain and when?]`
- **Observed Pain & Baseline:** `[Concrete quantitative baseline + qualitative evidence]`
- **OST Alternatives Considered (Rule of 3):**
  1. `[Option A — rejected because ...]`
  2. `[Option B — rejected because ...]`
  3. `[Option C — selected below]`

### 3.2 Appetite (Fixed Time, Variable Scope)
- **Batch Class:** `[ ] Small Batch (1--2 weeks)` | `[ ] Big Batch (4--6 weeks)`
- **Fixed Time Budget:** `[e.g., 2 weeks]`
- **Assigned Team:** `[e.g., 1 Senior Engineer + 0.5 Designer]`
- **Circuit Breaker Hard-Stop Date:** `[YYYY-MM-DD]`

### 3.3 Solution (Breadboard)
```text
[Place A] -> (Affordance) -> {System Effect} -> [Place B]
[Place B] -> (Affordance) -> [Place C]
```
- **Fat-Marker Notes:** `[High-level spatial grouping only; zero Figma pixel specs]`

### 3.4 Rabbit Holes & Pre-Baked Patches
| Hazard / Technical Trap | Pre-Baked Patch / Fallback |
| :--- | :--- |
| `[e.g., Third-party API rate limit or timeout]` | `[e.g., Synchronous cap + dead-letter log + manual retry]` |
| `[e.g., Legacy data migration edge cases]` | `[e.g., Apply strictly to net-new records; zero backfill]` |

### 3.5 No-Gos (Explicit Out-of-Scope Armor)
*Engineering is explicitly prohibited from building these in the active cycle:*
- **NO** `[Excluded feature / workflow #1]`
- **NO** `[Excluded feature / workflow #2]`
- **NO** `[Excluded edge case / admin UI #3]`

---

## 4. Hill Chart & Circuit Breaker Tracker

| Scope Slice | Phase (`Uphill` / `Top of Hill` / `Downhill` / `Done`) | Midpoint Check (`YYYY-MM-DD`) | Scope-Hammered Cuts (`~`) |
| :--- | :--- | :--- | :--- |
| `[Core Vertical Slice]` | `Uphill` | `[Pending]` | `[None yet]` |
| `[Secondary Slice]` | `Uphill` | `[Pending]` | `~ [Candidate cut if behind]` |

- **Default Circuit Breaker Rule:** If not shipped by `[YYYY-MM-DD]`, work stops automatically. No silent cycle rollovers.

---

## 5. Betting Table & Circuit Breaker History Log

| Cycle | Pitch ID | Appetite | Outcome (`Shipped` / `Killed by Circuit Breaker` / `No Bet`) | Post-Ship Metric Impact vs. OST Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `[2026-C06]` | `PITCH-001` | `[2 weeks]` | `In Flight` | `[Pending release]` |
