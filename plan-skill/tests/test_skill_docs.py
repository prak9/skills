from __future__ import annotations

import unittest
from pathlib import Path


PLAN_SKILL_ROOT = Path(__file__).resolve().parents[1]


class SkillDocsTests(unittest.TestCase):
    def test_skill_is_a_compact_router_with_progressive_disclosure(self) -> None:
        skill = (PLAN_SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        framing_ref = PLAN_SKILL_ROOT / "references" / "framing-and-readiness.md"
        loop_ref = PLAN_SKILL_ROOT / "references" / "loop-and-verification.md"
        completion_ref = PLAN_SKILL_ROOT / "references" / "completion-and-handoff.md"
        maintenance_ref = PLAN_SKILL_ROOT / "references" / "maintenance-and-audit.md"
        agent_config = (PLAN_SKILL_ROOT / "agents" / "openai.yaml").read_text(
            encoding="utf-8"
        )

        for ref in (framing_ref, loop_ref, completion_ref, maintenance_ref):
            self.assertTrue(ref.is_file(), f"Missing consolidated reference: {ref.name}")
            self.assertIn(f"references/{ref.name}", skill)

        self.assertNotIn("### Size Work", skill)
        self.assertNotIn("## Memory Discipline", skill)
        self.assertLessEqual(len(skill.splitlines()), 100)
        self.assertIn("lightest", agent_config.lower())

        framing = framing_ref.read_text(encoding="utf-8")
        for token in (
            "Strategic",
            "Tactical",
            "Declarative",
            "Imperative",
            "Known knowns",
            "Known unknowns",
            "Unknown knowns",
            "Unknown unknowns",
            "blind-spot pass",
            "implementation-notes.md",
            "False-positive loop",
            "intent debt",
            "Hypothesis-first",
        ):
            self.assertIn(token, framing)

        loop = loop_ref.read_text(encoding="utf-8")
        for token in (
            "Intent / setpoint",
            "Verification must be finer than the change",
            "maker's narrative",
            "judgment coverage map",
            "Comprehension Debt",
            "what green does NOT prove",
            "Max iterations",
            "Checker / independence",
            "Sensor stack / evidence path",
            "Granularity alignment",
            "Evaluator version / calibration",
            "Current Loop Attempt",
            "differential",
            "Independent Work Packet",
        ):
            self.assertIn(token, loop)

        completion = completion_ref.read_text(encoding="utf-8")
        for token in (
            "## 1. Status Vocabulary & Transitions",
            "## 2. Node Reflection (`R-*`)",
            "## 3. Completion Bar & Evidence-First Handoff",
            "Full Linear",
            "Loop",
            "Wrong / changed",
            "Right / preserve",
            "hidden chain-of-thought",
            "Evidence before summary",
            "Decisions made without asking",
            "Not checked",
        ):
            self.assertIn(token, completion)

        maintenance = maintenance_ref.read_text(encoding="utf-8")
        for token in (
            "## 1. Clean & Automated Slimming",
            "## 2. Optional Evidence Validity Snapshot",
            "## 3. Audit Checklist & Interruption Probe",
            "Preserve vs. Retire",
            "Completion Bar",
            "valid_in_recorded_scope",
            "stale",
            "evidence_missing",
            "uncheckable",
        ):
            self.assertIn(token, maintenance)

    def test_default_context_surfaces_have_explicit_budgets(self) -> None:
        skill = (PLAN_SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        lite = (PLAN_SKILL_ROOT / "assets" / "program-lite.template.md").read_text(
            encoding="utf-8"
        )
        full = (
            PLAN_SKILL_ROOT / "assets" / "program-full-starter.template.md"
        ).read_text(encoding="utf-8")
        task = (
            PLAN_SKILL_ROOT / "assets" / "task-full-starter.template.md"
        ).read_text(encoding="utf-8")
        memory = (
            PLAN_SKILL_ROOT / "assets" / "memory-starter.template.md"
        ).read_text(encoding="utf-8")
        markdown = "\n".join(
            path.read_text(encoding="utf-8")
            for path in PLAN_SKILL_ROOT.rglob("*.md")
        )

        self.assertLessEqual(len(skill.splitlines()), 100)
        self.assertLessEqual(len(lite.splitlines()), 53)
        for text in (lite, full):
            self.assertIn("Contract status", text)
            self.assertIn("Strategic defaults", text)
            self.assertIn("Tactical objective", text)
            self.assertIn("Imperative bounds", text)
            self.assertIn("Negotiable space", text)
            self.assertIn("Active unknowns", text)
            self.assertIn("Escalate when", text)
        self.assertIn("Preference refs / tactical overrides", task)
        self.assertIn("Specification sources", task)
        self.assertIn("Discovered unknowns / deviations", task)
        self.assertIn("## Reflection Log", lite)
        self.assertIn("| Node | Status | Action | Verification | Evidence | Reflection |", lite)
        self.assertIn("| Node | Status | Action | Verification | Evidence | Reflection |", task)
        self.assertIn("## Reflections", memory)
        self.assertIn("Wrong / changed", memory)
        self.assertIn("Right / preserve", memory)
        self.assertIn("Store trajectory events", memory)
        self.assertLessEqual(len(memory.splitlines()), 32)
        self.assertLessEqual(markdown.count("tasks/output/"), 35)

    def test_only_current_template_contracts_remain(self) -> None:
        assets = PLAN_SKILL_ROOT / "assets"
        templates = {path.name for path in assets.glob("*.template.md")}

        self.assertEqual(
            {
                "program-lite.template.md",
                "program-full-starter.template.md",
                "task-full-starter.template.md",
                "memory-starter.template.md",
            },
            templates,
        )


if __name__ == "__main__":
    unittest.main()
