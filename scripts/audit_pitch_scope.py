#!/usr/bin/env python3
"""
audit_pitch_scope.py — Standalone Shape Up Pitch & Product Risk Auditor.

Zero-dependency Python 3 stdlib script for the Google Antigravity `product-shaper`
agent skill. Scans specifications, PRDs, pitches, tickets, or documentation for:
  1. MISSING_APPETITE      — No bounded time budget (Small/Big Batch) or estimate-driven
                             Feature Factory timelines / story points.
  2. UNBOUNDED_SCOPE       — Wishlist bloat, vague "support all X" promises, or premature
                             high-fidelity pixel wireframes before breadboarding.
  3. MISSING_NO_GOS        — Specs that fail to declare explicit out-of-scope boundaries.
  4. RABBIT_HOLE_HAZARD    — Unpatched technical quicksand (multi-tenancy, custom migrations,
                             third-party webhooks, RBAC, real-time sync) without mitigation.
  5. FOUR_RISK_BLINDSPOT   — Missing Cagan Value/Business Viability verification, missing
                             DHM/Parity classification, or missing Circuit Breaker terms.

Exit Codes:
  0 — Clean audit (bet-ready scope and risk rigor)
  1 — One or more shaping smells or risk blindspots detected
  2 — CLI argument, I/O, or execution error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Pattern, Sequence, Set, Tuple

DEFAULT_EXCLUDES: Set[str] = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
    "coverage",
    "vendor",
    "target",
}

# Files that are skill reference templates/playbooks rather than active project pitches
SKILL_SELF_EXCLUDES: Set[str] = {
    "audit_pitch_scope.py",
    "shaping-playbook.md",
    "pitch-template.md",
    "SKILL.md",
}

SCAN_EXTENSIONS: Set[str] = {".md", ".markdown", ".txt", ".rst", ".adoc", ".json", ".yaml", ".yml"}

SEVERITY_ORDER: Dict[str, int] = {
    "CRITICAL": 3,
    "HIGH": 2,
    "MEDIUM": 1,
}

RuleSpec = Tuple[str, str, str, Pattern[str], str]

# ---------------------------------------------------------------------------
# Document Relevance Detection
# ---------------------------------------------------------------------------

SPEC_DOCUMENT_RE: Pattern[str] = re.compile(
    r"\b(pitch|prd|product\s+requirements?|feature\s+spec|rfc|proposal|"
    r"roadmap|epic|user\s+stor(y|ies)|scope|problem\s+statement|"
    r"appetite|functional\s+requirements?|milestone|betting\s+table)\b",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Document-Level Presence Checks
# ---------------------------------------------------------------------------

APPETITE_PRESENT_RE: Pattern[str] = re.compile(
    r"\b(appetite|small\s+batch|big\s+batch|time\s+budget|fixed\s+time|"
    r"duration_weeks|cycle\s+budget)\b",
    re.IGNORECASE,
)
TIME_BOUND_RE: Pattern[str] = re.compile(
    r"\b([1-6]\s*(?:week|wk|weeks|wks)|[1-9]\d?\s*(?:business\s+)?days?|"
    r"duration_weeks[\"']?\s*:\s*[1-6])\b",
    re.IGNORECASE,
)

NO_GOS_PRESENT_RE: Pattern[str] = re.compile(
    r"\b(no[\s-]?gos?|out[\s-]?of[\s-]?scope|explicitly\s+excluded|"
    r"deliberate\s+omissions?|not\s+building|non[\s-]?goals?|no_gos)\b",
    re.IGNORECASE,
)

RABBIT_HOLE_SECTION_RE: Pattern[str] = re.compile(
    r"\b(rabbit[\s-]?holes?|known\s+traps?|pre[\s-]?baked\s+patch|"
    r"fallback\s+strategy|mitigation|degraded\s+fallback|rabbit_holes)\b",
    re.IGNORECASE,
)

VALUE_RISK_RE: Pattern[str] = re.compile(
    r"\b(value\s+risk|customer\s+evidence|observed\s+pain|desired\s+outcome|"
    r"willingness\s+to\s+pay|cohort\s+drop[\s-]?off|assumption\s+test|"
    r"interview\s+evidence|ost_desired_outcome)\b",
    re.IGNORECASE,
)

VIABILITY_RISK_RE: Pattern[str] = re.compile(
    r"\b(business\s+viability|viability\s+risk|legal|compliance|gdpr|soc2|"
    r"security\s+review|finance|pricing\s+tier|margin|gtm|go[\s-]?to[\s-]?market|"
    r"business_viability)\b",
    re.IGNORECASE,
)

DHM_OR_PARITY_RE: Pattern[str] = re.compile(
    r"\b(dhm|hard[\s-]?to[\s-]?copy|margin[\s-]?enhancing|7\s+powers|"
    r"seven_powers|strategic\s+moat|parity\s*/\s*maintenance|"
    r"parity_maintenance|network\s+economies|switching\s+costs)\b",
    re.IGNORECASE,
)

CIRCUIT_BREAKER_RE: Pattern[str] = re.compile(
    r"\b(circuit\s+breaker|hard[\s-]?stop\s+date|auto[\s-]?kill|default\s+kill|"
    r"scope[\s-]?hammer|hill\s+chart|circuit_breaker)\b",
    re.IGNORECASE,
)

BREADBOARD_RE: Pattern[str] = re.compile(
    r"\[[^\]]+\]\s*->\s*\([^)]+\)\s*->\s*.+|\bbreadboard(ing)?\b|\bfat[\s-]?marker\b",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Line-Level Anti-Pattern Rules
# ---------------------------------------------------------------------------

ESTIMATE_ANTI_PATTERNS: List[RuleSpec] = [
    (
        "AP-002",
        "HIGH",
        "Estimate-Driven / Feature Factory Timeline Detected",
        re.compile(
            r"\b(story\s+points?|t[\s-]?shirt\s+siz(e|ing)|velocity\s+estimate|"
            r"how\s+long\s+will\s+this\s+take|timeline\s*:\s*tbd|"
            r"roll\s*over\s+to\s+next\s+sprint|extend\s+until\s+complete|"
            r"open[\s-]?ended\s+timeline|target\s+q[1-4]\s+maybe)\b",
            re.IGNORECASE,
        ),
        "Replace engineering estimates and sprint rollovers with a fixed Shape Up "
        "Appetite (Small Batch: 1-2 weeks; Big Batch: 4-6 weeks) and Circuit Breaker.",
    ),
    (
        "AP-003",
        "HIGH",
        "Oversized Appetite Exceeding 6-Week Big Batch Ceiling",
        re.compile(
            r"\b((?:[7-9]|[1-9]\d)\s*(?:weeks?|wks)|(?:[2-9]|1[0-2])\s*months?|"
            r"multi[\s-]?quarter\s+build)\b",
            re.IGNORECASE,
        ),
        "Decompose multi-month initiatives into an independently valuable 4-6 week "
        "Big Batch slice or a 1-2 week Small Batch bet.",
    ),
]

UNBOUNDED_SCOPE_RULES: List[RuleSpec] = [
    (
        "US-001",
        "CRITICAL",
        "Unbounded Wishlist Phrasing ('Support All' / 'Full Dashboard' / 'Comprehensive')",
        re.compile(
            r"\b(support\s+all\s+\w+|all\s+file\s+formats?|full\s+settings?\s+dashboard|"
            r"comprehensive\s+analytics?|complete\s+overhaul|all\s+edge\s+cases?|"
            r"seamless\s+integration\s+with\s+all|every\s+possible\s+\w+|"
            r"full[\s-]?featured\s+\w+|everything\s+users?\s+might\s+need|"
            r"end[\s-]?to[\s-]?end\s+enterprise\s+suite)\b",
            re.IGNORECASE,
        ),
        "Replace unbounded adjectives with concrete, minimal constraints (e.g., "
        "'UTF-8 CSV under 5MB only') and list excluded items under No-Gos.",
    ),
    (
        "US-002",
        "HIGH",
        "Premature High-Fidelity Visual UI Over-Specification",
        re.compile(
            r"\b(pixel[\s-]?perfect|final\s+figma\s+mocks?|exact\s+padding|"
            r"high[\s-]?fidelity\s+wireframes?|exact\s+hex\s+colors?|"
            r"mockup\s+attached\s+implement\s+verbatim)\b",
            re.IGNORECASE,
        ),
        "Replace pixel-level wireframes with a Breadboard ([Place] -> (Affordance) -> "
        "[Destination]) and Fat-Marker notes so builders retain UI craft autonomy.",
    ),
    (
        "US-003",
        "MEDIUM",
        "Vague Escape-Hatch Scope Phrasing ('Etc.' / 'And More' / 'Various')",
        re.compile(
            r"\b(and\s+much\s+more|and\s+more\s+integrations?|various\s+export\s+options?|"
            r"flexible\s+configuration\s+for\s+anything|tbd\s+features?)\b",
            re.IGNORECASE,
        ),
        "Enumerate the exact minimum set of affordances in scope and move open-ended "
        "ideas into explicit No-Gos.",
    ),
]

RABBIT_HOLE_TRIGGER_RULES: List[RuleSpec] = [
    (
        "RH-001",
        "HIGH",
        "Rabbit Hole Hazard: Multi-Tenancy or Custom Permissions / RBAC",
        re.compile(
            r"\b(multi[\s-]?tenan(?:t|cy)|custom\s+rbac|granular\s+permissions?|"
            r"row[\s-]?level\s+security|custom\s+acl|org[\s-]?hierarchy)\b",
            re.IGNORECASE,
        ),
        "Explicitly document this in Section 4 (Rabbit Holes) with a bounded patch "
        "(e.g., single Workspace Admin role) or move to No-Gos.",
    ),
    (
        "RH-002",
        "HIGH",
        "Rabbit Hole Hazard: Custom Data Migration or Historical Backfill",
        re.compile(
            r"\b(custom\s+migration|zero[\s-]?downtime\s+migration|historical\s+backfill|"
            r"legacy\s+data\s+import|bi[\s-]?directional\s+sync|schema\s+rewrite)\b",
            re.IGNORECASE,
        ),
        "Patch the migration hazard explicitly: scope to net-new records only, cap "
        "batch size, or isolate migration into a dedicated Small Batch.",
    ),
    (
        "RH-003",
        "HIGH",
        "Rabbit Hole Hazard: Third-Party Webhooks / External API Dependency",
        re.compile(
            r"\b(third[\s-]?party\s+webhooks?|external\s+api\s+sync|oauth\s+connector|"
            r"two[\s-]?way\s+webhook|real[\s-]?time\s+collaborative\s+editing|"
            r"crdt|operational\s+transform|billing\s+proration)\b",
            re.IGNORECASE,
        ),
        "Add a Rabbit Hole entry defining rate-limit handling, degraded fallbacks, "
        "dead-letter logging, or a simpler synchronous alternative.",
    ),
]


# ---------------------------------------------------------------------------
# Scanning Engine
# ---------------------------------------------------------------------------


def make_finding(
    category: str,
    rule_id: str,
    severity: str,
    title: str,
    file_path: str,
    line_number: int,
    snippet: str,
    remediation: str,
) -> Dict[str, Any]:
    """Create a normalized audit finding record."""
    clean_snippet = " ".join(snippet.strip().split())
    if len(clean_snippet) > 120:
        clean_snippet = clean_snippet[:117] + "..."
    return {
        "category": category,
        "rule_id": rule_id,
        "severity": severity,
        "title": title,
        "file": file_path,
        "line": line_number,
        "snippet": clean_snippet,
        "remediation": remediation,
    }


def is_binary_file(path: Path) -> bool:
    """Return True if the file appears to contain binary null bytes."""
    try:
        with path.open("rb") as fh:
            return b"\x00" in fh.read(2048)
    except OSError:
        return True


def collect_target_files(target: Path, excludes: Set[str]) -> List[Path]:
    """Collect candidate specification/pitch files from target file or workspace."""
    if target.is_file():
        return [target]

    collected: List[Path] = []
    for root, dirnames, filenames in os.walk(target):
        dirnames[:] = sorted(d for d in dirnames if d not in excludes)
        for filename in sorted(filenames):
            if filename in excludes:
                continue
            fpath = Path(root) / filename
            if fpath.suffix.lower() in SCAN_EXTENSIONS and not is_binary_file(fpath):
                collected.append(fpath)
    return collected


def apply_line_rules(
    lines: Sequence[str],
    rules: Sequence[RuleSpec],
    category: str,
    rel_path: str,
    skip_if_mitigated: bool = False,
) -> List[Dict[str, Any]]:
    """Evaluate line-level regex rules with per-rule deduplication per file."""
    findings: List[Dict[str, Any]] = []
    seen_counts: Dict[str, int] = {}

    for idx, line in enumerate(lines, start=1):
        # Ignore lines explicitly framed as No-Gos (e.g., "- NO custom RBAC")
        if skip_if_mitigated and re.match(
            r"^\s*[-*]?\s*(\*\*)?(no|not|exclude[sd]?|out\s+of\s+scope)\b",
            line,
            re.IGNORECASE,
        ):
            continue

        for rule_id, severity, title, pattern, remediation in rules:
            if seen_counts.get(rule_id, 0) >= 3:
                continue
            if pattern.search(line):
                seen_counts[rule_id] = seen_counts.get(rule_id, 0) + 1
                findings.append(
                    make_finding(
                        category=category,
                        rule_id=rule_id,
                        severity=severity,
                        title=title,
                        file_path=rel_path,
                        line_number=idx,
                        snippet=line,
                        remediation=remediation,
                    )
                )
    return findings


def is_spec_candidate(fpath: Path, content: str, explicit_file: bool) -> bool:
    """Determine whether a document should be audited as a product spec/pitch."""
    if explicit_file:
        return True
    lower_parts = {p.lower() for p in fpath.parts}
    if lower_parts & {".agents", ".specs", "specs", "docs", "pitches", "rfcs"}:
        return bool(SPEC_DOCUMENT_RE.search(content))
    if re.search(r"(pitch|prd|spec|rfc|roadmap|proposal)", fpath.name, re.IGNORECASE):
        return True
    return len(SPEC_DOCUMENT_RE.findall(content)) >= 3


def audit_document(
    fpath: Path, base_dir: Path, explicit_file: bool
) -> Tuple[bool, List[Dict[str, Any]]]:
    """Audit a single specification/pitch document. Returns (was_audited, findings)."""
    try:
        content = fpath.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False, []

    if not is_spec_candidate(fpath, content, explicit_file):
        return False, []

    try:
        rel_path = str(fpath.relative_to(base_dir))
    except ValueError:
        rel_path = str(fpath)

    lines = content.splitlines()
    findings: List[Dict[str, Any]] = []

    # 1. Missing Appetite & Estimate Anti-Patterns
    has_appetite_label = bool(APPETITE_PRESENT_RE.search(content))
    has_time_bound = bool(TIME_BOUND_RE.search(content))
    if not (has_appetite_label and has_time_bound):
        findings.append(
            make_finding(
                category="MISSING_APPETITE",
                rule_id="AP-001",
                severity="CRITICAL",
                title="Missing Bounded Shape Up Appetite (Time Budget)",
                file_path=rel_path,
                line_number=1,
                snippet="Specification lacks an explicit Small Batch (1-2w) or Big Batch (4-6w) Appetite.",
                remediation=(
                    "Declare a fixed time budget (e.g., 'Appetite: Small Batch — 2 weeks') "
                    "and enforce Fixed Time, Variable Scope."
                ),
            )
        )

    findings.extend(
        apply_line_rules(lines, ESTIMATE_ANTI_PATTERNS, "MISSING_APPETITE", rel_path)
    )

    # 2. Unbounded Scope & Wishlist Smells
    findings.extend(
        apply_line_rules(lines, UNBOUNDED_SCOPE_RULES, "UNBOUNDED_SCOPE", rel_path)
    )

    if not BREADBOARD_RE.search(content):
        findings.append(
            make_finding(
                category="UNBOUNDED_SCOPE",
                rule_id="US-004",
                severity="MEDIUM",
                title="Missing Breadboard or Fat-Marker Solution Wiring",
                file_path=rel_path,
                line_number=1,
                snippet="No breadboard flows ([Place] -> (Affordance) -> [Destination]) detected.",
                remediation=(
                    "Specify core Places, Affordances, and Connections using breadboarding "
                    "notation before handing off to engineering."
                ),
            )
        )

    # 3. Missing No-Gos
    if not NO_GOS_PRESENT_RE.search(content):
        findings.append(
            make_finding(
                category="MISSING_NO_GOS",
                rule_id="NG-001",
                severity="CRITICAL",
                title="Missing Explicit 'No-Gos' (Out-of-Scope Boundaries)",
                file_path=rel_path,
                line_number=1,
                snippet="No 'No-Gos' or 'Out of Scope' section declaring deliberate exclusions.",
                remediation=(
                    "Add Section 5 (No-Gos) listing at least 2-3 adjacent features or edge "
                    "cases deliberately cut from this cycle."
                ),
            )
        )

    # 4. Rabbit Hole Hazards (unmitigated complex dependencies)
    has_rabbit_hole_mitigation = bool(RABBIT_HOLE_SECTION_RE.search(content))
    rh_hits = apply_line_rules(
        lines,
        RABBIT_HOLE_TRIGGER_RULES,
        "RABBIT_HOLE_HAZARD",
        rel_path,
        skip_if_mitigated=True,
    )
    if rh_hits and not has_rabbit_hole_mitigation:
        findings.extend(rh_hits)
    elif not has_rabbit_hole_mitigation:
        findings.append(
            make_finding(
                category="RABBIT_HOLE_HAZARD",
                rule_id="RH-004",
                severity="HIGH",
                title="Missing 'Rabbit Holes' Risk-Mapping Section",
                file_path=rel_path,
                line_number=1,
                snippet="Specification omits explicit Rabbit Holes, edge-case traps, and fallbacks.",
                remediation=(
                    "Add Section 4 (Rabbit Holes) enumerating technical/dependency hazards "
                    "and their pre-baked patches before betting."
                ),
            )
        )

    # 5. Marty Cagan 4-Risk Blindspots & Strategic Moat / Circuit Breaker Checks
    if not VALUE_RISK_RE.search(content):
        findings.append(
            make_finding(
                category="FOUR_RISK_BLINDSPOT",
                rule_id="FR-001",
                severity="CRITICAL",
                title="Cagan Value Risk Blindspot (No Evidence or Desired Outcome)",
                file_path=rel_path,
                line_number=1,
                snippet="Missing Value Risk validation, customer evidence, or OST Desired Outcome.",
                remediation=(
                    "Anchor the pitch to an OST Desired Outcome and document concrete "
                    "behavioral/customer evidence retiring Value Risk."
                ),
            )
        )

    if not VIABILITY_RISK_RE.search(content):
        findings.append(
            make_finding(
                category="FOUR_RISK_BLINDSPOT",
                rule_id="FR-002",
                severity="HIGH",
                title="Cagan Business Viability Risk Blindspot",
                file_path=rel_path,
                line_number=1,
                snippet="No Business Viability check (legal, compliance, pricing, finance, or GTM).",
                remediation=(
                    "Audit and record Business Viability Risk (1-5) covering legal, "
                    "security/compliance, margin, and GTM alignment."
                ),
            )
        )

    if not DHM_OR_PARITY_RE.search(content):
        findings.append(
            make_finding(
                category="FOUR_RISK_BLINDSPOT",
                rule_id="FR-003",
                severity="MEDIUM",
                title="Missing DHM / 7 Powers Strategic Moat or Parity Classification",
                file_path=rel_path,
                line_number=1,
                snippet="Pitch lacks DHM moat evaluation or explicit [PARITY / MAINTENANCE] label.",
                remediation=(
                    "Score the bet against DHM & 7 Powers; if it does not build a moat, "
                    "explicitly tag it [PARITY / MAINTENANCE] and cap appetite."
                ),
            )
        )

    if not CIRCUIT_BREAKER_RE.search(content):
        findings.append(
            make_finding(
                category="FOUR_RISK_BLINDSPOT",
                rule_id="FR-004",
                severity="HIGH",
                title="Missing Circuit Breaker Kill-Switch & Scope-Hammering Plan",
                file_path=rel_path,
                line_number=1,
                snippet="No Circuit Breaker hard-stop date or scope-hammering priority defined.",
                remediation=(
                    "Add a Circuit Breaker contract specifying the cycle end date, "
                    "midpoint Hill Chart check, and default kill rule."
                ),
            )
        )

    return True, findings


# ---------------------------------------------------------------------------
# Report Assembly & Rendering
# ---------------------------------------------------------------------------


def build_report(
    target: str,
    files_inspected: int,
    specs_audited: int,
    findings: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Assemble deterministic JSON-serializable audit report."""
    by_category: Dict[str, int] = {
        "MISSING_APPETITE": 0,
        "UNBOUNDED_SCOPE": 0,
        "MISSING_NO_GOS": 0,
        "RABBIT_HOLE_HAZARD": 0,
        "FOUR_RISK_BLINDSPOT": 0,
    }
    by_severity: Dict[str, int] = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0}

    for item in findings:
        by_category[item["category"]] = by_category.get(item["category"], 0) + 1
        by_severity[item["severity"]] = by_severity.get(item["severity"], 0) + 1

    sorted_findings = sorted(
        findings,
        key=lambda f: (
            -SEVERITY_ORDER.get(f["severity"], 0),
            f["category"],
            f["file"],
            f["line"],
        ),
    )

    return {
        "status": "CLEAN" if not sorted_findings else "SMELLS_FOUND",
        "target": target,
        "files_inspected": files_inspected,
        "specs_audited": specs_audited,
        "total_findings": len(sorted_findings),
        "by_severity": by_severity,
        "by_category": by_category,
        "findings": sorted_findings,
    }


def render_table(report: Dict[str, Any]) -> str:
    """Render clean ASCII table summary with remediation guidance."""
    lines: List[str] = []
    lines.append("=" * 100)
    lines.append("PRODUCT SHAPER — PITCH SCOPE & 4-RISK AUDIT")
    lines.append("=" * 100)
    lines.append(
        f"Target: {report['target']} | Inspected: {report['files_inspected']} | "
        f"Specs Audited: {report['specs_audited']} | Status: {report['status']} | "
        f"Findings: {report['total_findings']}"
    )
    sev = report["by_severity"]
    cat = report["by_category"]
    lines.append(
        f"Severity   -> CRITICAL: {sev['CRITICAL']}  HIGH: {sev['HIGH']}  MEDIUM: {sev['MEDIUM']}"
    )
    lines.append(
        f"Categories -> MISSING_APPETITE: {cat['MISSING_APPETITE']}  "
        f"UNBOUNDED_SCOPE: {cat['UNBOUNDED_SCOPE']}  "
        f"MISSING_NO_GOS: {cat['MISSING_NO_GOS']}  "
        f"RABBIT_HOLE_HAZARD: {cat['RABBIT_HOLE_HAZARD']}  "
        f"FOUR_RISK_BLINDSPOT: {cat['FOUR_RISK_BLINDSPOT']}"
    )
    lines.append("-" * 100)

    if not report["findings"]:
        lines.append("PASS: All audited pitches/specs satisfy Shape Up, Cagan 4-Risk, and DHM guardrails.")
        lines.append("=" * 100)
        return "\n".join(lines)

    headers = ["SEV", "RULE", "CATEGORY", "LOCATION", "FINDING"]
    rows: List[List[str]] = []
    for f in report["findings"]:
        loc = f"{f['file']}:{f['line']}"
        if len(loc) > 32:
            loc = "..." + loc[-29:]
        title = f["title"]
        if len(title) > 42:
            title = title[:39] + "..."
        rows.append([f["severity"], f["rule_id"], f["category"], loc, title])

    widths = [
        max(len(headers[i]), max((len(r[i]) for r in rows), default=0))
        for i in range(len(headers))
    ]

    def fmt_row(cols: Sequence[str]) -> str:
        return " | ".join(col.ljust(widths[i]) for i, col in enumerate(cols))

    lines.append(fmt_row(headers))
    lines.append("-+-".join("-" * w for w in widths))
    for row in rows:
        lines.append(fmt_row(row))

    lines.append("-" * 100)
    lines.append("REMEDIATION DETAILS:")
    for idx, f in enumerate(report["findings"], start=1):
        lines.append(
            f"  [{idx}] ({f['severity']} / {f['rule_id']}) {f['file']}:{f['line']} -- {f['title']}"
        )
        lines.append(f"      Evidence : {f['snippet']}")
        lines.append(f"      Shape Fix: {f['remediation']}")
    lines.append("=" * 100)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="audit_pitch_scope.py",
        description=(
            "Audit product pitches, PRDs, and specs for missing Appetite, unbounded "
            "wishlist scope, missing No-Gos, unpatched Rabbit Holes, and Cagan 4-Risk blindspots."
        ),
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Path to workspace directory or individual pitch/PRD file (default: current directory).",
    )
    parser.add_argument(
        "--format",
        choices=["table", "json"],
        default="table",
        help="Output format (default: table).",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        help="Additional directory or file name to exclude (may be repeated).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    try:
        args = parse_args(argv if argv is not None else sys.argv[1:])
        target_path = Path(args.target).resolve()

        if not target_path.exists():
            print(
                f"ERROR: Target path does not exist: {args.target}",
                file=sys.stderr,
            )
            return 2

        explicit_file = target_path.is_file()
        excludes = set(DEFAULT_EXCLUDES) | set(args.exclude)
        if not explicit_file:
            excludes |= SKILL_SELF_EXCLUDES

        files = collect_target_files(target_path, excludes)
        base_dir = target_path if target_path.is_dir() else target_path.parent

        all_findings: List[Dict[str, Any]] = []
        specs_audited = 0
        for fpath in files:
            audited, file_findings = audit_document(fpath, base_dir, explicit_file)
            if audited:
                specs_audited += 1
                all_findings.extend(file_findings)

        report = build_report(
            target=str(target_path),
            files_inspected=len(files),
            specs_audited=specs_audited,
            findings=all_findings,
        )

        if args.format == "json":
            print(json.dumps(report, indent=2))
        else:
            print(render_table(report))

        return 1 if report["total_findings"] > 0 else 0

    except KeyboardInterrupt:
        print("ERROR: Audit interrupted by user.", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: Unexpected failure during audit: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
