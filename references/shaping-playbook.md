# Product Shaping Quantitative Playbook & Reference Rubrics

This playbook encodes the quantitative scoring rubrics, breadboarding syntax, strategic moat matrices, and scope-hammering protocols used by the `product-shaper` skill.

---

## 1. Marty Cagan's 4 Fundamental Product Risks — Quantitative Rubric

Before a shaped bet reaches the Betting Table, all four risks must be explicitly scored on a **1--5 Severity Scale** ($1 = \text{Negligible Risk}$, $5 = \text{Existential Blocker}$).

### 1--5 Severity Scale & Mandatory Evidence Gate

| Score | Severity Tier | Value Risk (Customer Demand) | Usability Risk (UX Comprehension) | Feasibility Risk (Tech & Appetite) | Business Viability Risk (Legal / Finance / GTM) | Mandatory Gate Action |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **De-Risked** | Proven via live behavioral cohort data or paid commitments | Validated in moderated tests ($\ge 85\%$ unassisted completion) | Proven stack; zero novel infrastructure; fits easily in appetite | Pre-cleared by Legal, Security, Finance, and GTM | **Clear to Bet** |
| **2** | **Low** | Strong analogous behavior in adjacent product workflow | Follows established UI patterns; minor copy ambiguity | Minor API/schema changes; well-understood dependencies | Standard TOS/pricing applies; no compliance delta | **Clear to Bet** |
| **3** | **Moderate** | Customer interview pull only (stated intent, no behavior yet) | Novel interaction flow; untested with real target users | Contains 1--2 known Rabbit Holes requiring architectural spikes | Requires pricing tier check, support training, or vendor review | **Patch & Mitigate in Pitch** |
| **4** | **High** | Internal stakeholder assumption; weak/mixed user evidence | Complex multi-step workflow likely to stall first-time users | Unproven third-party API, heavy migration, or tight appetite fit | Potential GDPR/SOC2/PCI impact or channel/margin conflict | **BLOCK: Run Assumption Test First** |
| **5** | **Critical** | Pure founder/exec hunch; contradicts observed retention data | Requires major behavior change with zero prototype validation | Exceeds Big Batch (6 wks) or requires R&D breakthrough | Violates legal/regulatory mandate or destroys unit economics | **KILL or Re-Shape Immediately** |

### Composite Risk Triage Rule

$$\text{Max Risk} = \max(R_{\text{value}}, R_{\text{usability}}, R_{\text{feasibility}}, R_{\text{viability}})$$
$$\text{Total Risk Index} = R_{\text{value}} + R_{\text{usability}} + R_{\text{feasibility}} + R_{\text{viability}} \in [4, 20]$$

- **Bet-Ready:** $\text{Max Risk} \le 3$ AND $\text{Total Risk Index} \le 10$.
- **Discovery Required (Do Not Bet):** $\text{Max Risk} \ge 4$ OR $\text{Total Risk Index} > 10$. Run targeted Assumption Tests until offending risks drop to $\le 3$.

---

## 2. Teresa Torres's Opportunity Solution Tree (OST) Protocol

Prevent "solution-first" tunneling by anchoring every shaped bet to a clear vertical trace from Outcome to Assumption Test.

### Canonical OST Structure

```text
[DESIRED OUTCOME] (Quantitative product metric, e.g., Increase D14 Team Activation from 22% -> 35%)
  ├── [OPPORTUNITY A] (Customer pain/need observed in interviews, e.g., "Admins stall inviting teammates")
  │     ├── [SOLUTION A1] Magic-link domain auto-join
  │     │     └── [ASSUMPTION TEST] Concierge onboarding with 5 trial admins (Value + Viability)
  │     ├── [SOLUTION A2] Slack workspace member importer
  │     │     └── [ASSUMPTION TEST] 1-day OAuth scope & rate-limit spike (Feasibility)
  │     └── [SOLUTION A3] Shared read-only view with 1-click upgrade CTA  <-- SELECTED FOR SHAPING
  │           └── [ASSUMPTION TEST] Clickable prototype test with 6 users (Usability)
  └── [OPPORTUNITY B] (Adjacent customer pain — explicitly DEFERRED this cycle)
```

### OST Discipline Rules
1. **Outcome Over Output:** Never write *"Launch Feature X"* as a Desired Outcome. Outcomes measure changes in customer behavior that drive business value.
2. **Rule of Three Solutions:** Never shape the first solution proposed. Always compare at least **3 distinct solutions** targeting the same Opportunity to expose hidden trade-offs.
3. **Test Assumptions, Not Whole Features:** Decompose the winning solution into its riskiest assumptions and test them in hours/days before betting weeks of engineering.

---

## 3. Ryan Singer's *Shape Up* Mechanics

### A. Appetite Sizing Guidelines (Appetite vs. Estimates)

| Batch Class | Fixed Time Budget | Typical Team Allocation | Appropriate Scope Profile | Circuit Breaker Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Micro-Fix / Bug** | $< 2$ days | 1 engineer (Cooldown only) | Isolated defects, copy fixes, telemetry patches | Never enters Betting Table; handled in Cooldown |
| **Small Batch** | **1 -- 2 weeks** | 1 senior engineer (+ part-time designer) | Single core flow, parity/maintenance work, targeted optimization, internal tooling | Hard stop at Day 10; auto-kill if incomplete |
| **Big Batch** | **4 -- 6 weeks** | 1--2 engineers + 1 product designer | Net-new core capability, strategic moat bet, cross-cutting workflow | Hard stop at Week 6; **never** exceed 6 weeks |
| **Cooldown** | **2 weeks** (post-cycle) | Full product/eng team | Bug smash, refactoring, exploratory spikes, shaping next cycle's pitches | Zero new feature bets scheduled during Cooldown |

*Rule:* If a problem appears to require $> 6$ weeks, it is **unshaped**. Decompose it into an independent $4\text{--}6$ week Big Batch slice that delivers standalone customer value, or cut scope until it fits.

### B. Breadboarding Syntax Notation

Breadboards borrow from electrical engineering: they define **components and wiring** without deciding industrial design or visual layout.

**Canonical Notation:**
- **`[Place]`** — A screen, page, modal, email, CLI prompt, or view the user navigates to.
- **`(Affordance)`** — An interactive element, input, button, toggle, system trigger, or data read inside a Place.
- **`->`** — A directional transition, state mutation, or data flow leading to another Place or System Effect.
- **`{System Effect}`** — Optional backend/async side effect (e.g., `{Emit telemetry}`, `{Send webhook}`).

**Syntax Template:**
```text
[Place A] -> (Affordance / User Action) -> {Optional System Effect} -> [Destination Place B]
```

**Worked Example (Self-Serve CSV Import Shaped Bet):**
```text
[Project Dashboard] -> (Click "Import CSV") -> [Upload Modal]
[Upload Modal] -> (Drop file <= 5MB) -> {Parse headers client-side} -> [Column Mapping View]
[Upload Modal] -> (Drop file > 5MB) -> [Inline Error: "Split file under 5MB"]  # Rabbit Hole patch
[Column Mapping View] -> (Map 3 required fields: Name, Email, Role) -> (Click "Import") -> {Sync insert batch} -> [Import Summary Banner]
[Import Summary Banner] -> (View skipped rows CSV download) -> [Local File Download]
```

**Fat-Marker Sketch Rules (Only When Spatial Arrangement Matters):**
1. Drawn conceptually as if using a thick Sharpie marker—impossible to specify fonts, padding, hex codes, or exact breakpoints.
2. Allowed to show **relative grouping** (e.g., side-by-side comparison vs. stepped modal).
3. **Strictly Forbidden:** Figma high-fidelity mockups, CSS token specs, pixel dimensions, or exhaustive UI state matrices during shaping.

---

## 4. Strategic Moat Matrix: Gibson Biddle's DHM + Hamilton Helmer's 7 Powers

Before allocating Big Batch appetite, verify whether the bet compounds long-term competitive advantage or merely pays "table stakes" rent.

### A. Gibson Biddle's DHM Filter

| Pillar | Core Diagnostic Question | Score (0--2) |
| :--- | :--- | :--- |
| **D — Delight** | Does this solve an acute customer pain $10\times$ better, faster, or simpler than status quo alternatives? | `0` = Meh / `1` = Useful / `2` = Clear Delight |
| **H — Hard-to-Copy** | Would a well-funded competitor need $> 6\text{--}12$ months, proprietary data, ecosystem lock-in, or structural change to replicate this? | `0` = Trivial clone / `1` = Moderate moat / `2` = Structurally hard |
| **M — Margin-Enhancing** | Does this increase willingness-to-pay (ARPU), boost net retention, lower CAC, or reduce cost-to-serve? | `0` = Margin neutral/drag / `1` = Indirect lift / `2` = Direct margin gain |

- **DHM Score $\ge 4$ (with $D \ge 1$ and $H \ge 1$):** **Strategic Moat Bet** — Eligible for Big Batch appetite.
- **DHM Score $< 4$:** **Mandatory `[PARITY / MAINTENANCE]` Label** — Must justify why inaction causes churn or compliance failure; cap at Small Batch appetite.

### B. Hamilton Helmer's 7 Powers Diagnostic Matrix

| Power | Mechanism of Persistent Differential Return | Self-Assessment Prompt |
| :--- | :--- | :--- |
| **1. Scale Economies** | Per-unit cost declines sharply as volume grows | Does this bet unlock fixed-cost leverage competitors with smaller volume cannot match? |
| **2. Network Economies** | Product value increases for every user as more users join | Does this feature create cross-user or cross-org value loops (e.g., shared workspaces, marketplaces)? |
| **3. Counter-Positioning** | New superior model incumbents refuse to copy because it cannibalizes their existing cash cow | Would copying this destroy an incumbent's current pricing or sales motion? |
| **4. Switching Costs** | High financial, procedural, or relational cost for customers to migrate away | Does this embed deeply into daily workflows, historical records, or team habits? |
| **5. Branding** | Objective value attribution earned through long-term historical trust/reliability | Does this strengthen unmistakable category trust or quality differentiation? |
| **6. Cornered Resource** | Preferential access to a coveted asset (proprietary dataset, talent, IP, distribution exclusivity) | Does this generate or compound a proprietary asset competitors cannot legally buy? |
| **7. Process Power** | Embedded organizational complexity/know-how enabling superior cost or quality | Does this codify a hard-to-replicate operational advantage? |

---

## 5. Circuit Breaker Execution & Scope-Hammering Playbook

### The Hill Chart Progress Discipline
Every shaped bet moves over a two-sided hill:
- **Uphill (0% -- 50%):** *Figuring it out* — resolving unknowns, validating tricky integrations, proving the core vertical slice works.
- **Top of the Hill (50%):** *No unknowns remain* — all risk is retired; remaining work is pure execution.
- **Downhill (50% -- 100%):** *Making it happen* — finishing, polishing, QA, and shipping.

*Checkpoint Rule:* If a scope is still **Uphill** past **50% of the Appetite elapsed**, immediately trigger **Scope Hammering** rather than hoping velocity improves.

### Four Scope-Hammering Maneuvers (Fixed Time, Variable Scope)
1. **Must-Have vs. Nice-to-Have Triage (`~` Notation):** Flag every non-essential polish item with a tilde (`~`). Ship strictly the unmarked core first; build `~` items only if time remains before the deadline.
2. **Static Fallback:** Replace dynamic/configurable UI (e.g., custom date-range pickers, custom rule builders) with sensible hardcoded defaults (e.g., "Last 30 Days").
3. **Manual Admin Escape Hatch:** Cut self-serve settings, bulk deletion, or rare admin UIs; handle rare edge cases via internal CLI/SQL runbook until demand proves automation is worth a future Small Batch.
4. **Edge-Case Amputation:** Explicitly return a clean, honest validation message for rare inputs (e.g., files $> 5\text{ MB}$, nested sub-teams) rather than engineering distributed async pipelines inside a 2-week appetite.

### Circuit Breaker Protocol (Default Kill Switch)
- **Trigger:** Cycle end date arrives and the shaped bet is not shipped to production.
- **Automatic Action:** **STOP WORK.** Do not roll the remaining tasks into the next cycle automatically.
- **Post-Trip Review (Max 45 minutes):**
  1. Diagnose *why* it tripped: Was it an unspotted Rabbit Hole, failure to scope-hammer, or a Feasibility misjudgment?
  2. Decide: **Abandon** (problem isn't worth another cycle) OR **Re-Shape from Scratch** as a new pitch competing fairly against all other bets at the next Betting Table.
