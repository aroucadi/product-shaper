#!/usr/bin/env python3
"""
Unit tests for audit_pitch_scope.py script.
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# Add scripts directory to sys.path
SCRIPT_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from audit_pitch_scope import (
    audit_document,
    main,
)


class TestAuditPitchScope(unittest.TestCase):
    """Test suite for audit_pitch_scope verification logic."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base_dir = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_clean_pitch(self) -> None:
        """Test that a fully shaped pitch produces zero findings."""
        sample_pitch = """
# Pitch: Shareable Read-Only Snapshots

### 1. Problem
Customer context: Team leads must share reports.
Observed pain: Seat-gated access forces screenshots.
Baseline evidence: Cohort drop-off data shows 76% single player.

### 2. Appetite
Appetite: Small Batch (2 weeks).
Team: 1 Senior Engineer.
Circuit Breaker Date: 2026-12-14.

### 3. Solution
Breadboard flow:
[Report View] -> (Click Share) -> [Share Popover]

### 4. Rabbit Holes
Rabbit Hole 1: Live DB sync leak.
Pre-baked patch: Freeze immutable JSON snapshot.

### 5. No-Gos
- NO custom expiration pickers
- NO role-based section redaction

### Four Risks & Strategic Moat
- Value: Score 2. Verified in 6 interviews.
- Usability: Score 2. Tested with 6 users.
- Feasibility: Score 2. Standard object storage.
- Business Viability: Score 2. Security approved.
- Strategic Moat: DHM score 5. Network economies.
"""
        test_file = self.base_dir / "sample_pitch.md"
        test_file.write_text(sample_pitch, encoding="utf-8")
        audited, findings = audit_document(test_file, self.base_dir, explicit_file=True)
        self.assertTrue(audited)
        critical_high = [f for f in findings if f["severity"] in ("CRITICAL", "HIGH")]
        self.assertEqual(len(critical_high), 0)

    def test_missing_appetite_detected(self) -> None:
        """Test that missing appetite triggers an audit finding."""
        incomplete_pitch = """
# Feature Spec: Widget V2
We need to build a new widget because users asked for it.
Estimate: 35 story points, 3 sprints.
"""
        test_file = self.base_dir / "incomplete_pitch.md"
        test_file.write_text(incomplete_pitch, encoding="utf-8")
        audited, findings = audit_document(test_file, self.base_dir, explicit_file=True)
        self.assertTrue(audited)
        appetite_findings = [f for f in findings if f["category"] == "MISSING_APPETITE"]
        self.assertTrue(len(appetite_findings) > 0)

    def test_missing_no_gos_detected(self) -> None:
        """Test that missing no-gos triggers an audit finding."""
        pitch_without_nogos = """
# Pitch: Quick Feature
Appetite: Small Batch (2 weeks).
Team: 1 engineer.
Problem: Needs quick solution.
Solution: [Dashboard] -> (Click) -> [Result]
Rabbit Holes:
Hazard: API latency. Patch: Timeout at 5s.
"""
        test_file = self.base_dir / "no_nogos.md"
        test_file.write_text(pitch_without_nogos, encoding="utf-8")
        audited, findings = audit_document(test_file, self.base_dir, explicit_file=True)
        self.assertTrue(audited)
        nogos_findings = [f for f in findings if f["category"] == "MISSING_NO_GOS"]
        self.assertTrue(len(nogos_findings) > 0)

    def test_repo_sample_pitch_is_clean(self) -> None:
        """Verify that the repository's sample pitch in .agents/product-pitch.md is clean."""
        repo_pitch = Path(__file__).resolve().parent.parent / ".agents" / "product-pitch.md"
        if repo_pitch.exists():
            audited, findings = audit_document(repo_pitch, repo_pitch.parent, explicit_file=True)
            self.assertTrue(audited)
            self.assertEqual(len(findings), 0, f"Unexpected findings in sample pitch: {findings}")

    def test_cli_main_clean_exit(self) -> None:
        """Verify main() returns 0 on a clean pitch."""
        repo_pitch = Path(__file__).resolve().parent.parent / ".agents" / "product-pitch.md"
        if repo_pitch.exists():
            exit_code = main([str(repo_pitch), "--format", "json"])
            self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
