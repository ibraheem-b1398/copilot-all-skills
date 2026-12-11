#!/usr/bin/env python3
"""Static repository checks; these do not certify live model behavior."""
import hashlib
import json
import re
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".claude/skills/universal-omniskill"
ENTRY = SKILL_ROOT / "SKILL.md"


def text(relative):
    return (SKILL_ROOT / relative).read_text(encoding="utf-8")


class SkillAcceptanceTests(unittest.TestCase):
    def test_01_metadata_validity(self):
        """T01: frontmatter fields satisfy repository and Agent Skill constraints."""
        raw = ENTRY.read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", raw, re.S)
        self.assertIsNotNone(match)
        fields = dict(line.split(":", 1) for line in match.group(1).splitlines())
        name = fields["name"].strip()
        description = fields["description"].strip()
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)
        self.assertNotIn("claude", name)
        self.assertGreater(len(description), 0)
        self.assertLessEqual(len(description), 1024)
        self.assertEqual(raw, (ROOT / "UNIVERSAL-OMNISKILL/SKILL.md").read_text(encoding="utf-8"))

    def test_02_directory_structure(self):
        """T02: expected core, domain, quality, safety, shared and manifests exist."""
        for path in ("core/orchestration.md", "core/workflows.md", "domains", "manifest/domains.yaml", "manifest/modules.yaml", "manifest/capabilities.yaml", "quality/quality-framework.md", "safety/safety-framework.md", "shared/research-and-verification.md"):
            self.assertTrue((SKILL_ROOT / path).exists(), path)
        self.assertEqual(len(list((SKILL_ROOT / "domains").glob("*/README.md"))), 25)

    def test_03_main_skill_readability(self):
        """T03: concise entrypoint has required routing, operating and limitation guidance."""
        raw = ENTRY.read_text(encoding="utf-8")
        self.assertLess(len(raw.splitlines()), 500)
        for phrase in ("Operating loop", "Progressive-disclosure routing", "Quality and safety gates", "Limits"):
            self.assertIn(phrase, raw)

    def test_04_reference_integrity(self):
        """T04: every relative Markdown reference in bundled content resolves."""
        files = [p for p in SKILL_ROOT.rglob("*") if p.is_file()]
        known = {p.resolve() for p in files}
        pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
        errors = []
        for md in (p for p in files if p.suffix == ".md"):
            for target in pattern.findall(md.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                local = target.split("#", 1)[0].split("?", 1)[0]
                if local and (md.parent / local).resolve() not in known:
                    errors.append(f"{md.relative_to(SKILL_ROOT)} -> {target}")
        self.assertEqual(errors, [])

    def test_05_module_naming_consistency(self):
        """T05: unique specialist IDs and module paths match the generated inventory."""
        modules = json.loads(text("manifest/modules.yaml"))
        ids = [item["id"] for item in modules]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(modules), 75)
        self.assertEqual(sum(item["id"].startswith("LANG-") for item in modules), 25)
        self.assertEqual(sum(item["id"].startswith("D") for item in modules), 50)
        for module in modules:
            self.assertTrue((SKILL_ROOT / module["path"]).is_file(), module["path"])
            self.assertRegex(module["id"], r"^(D\d{2}-S\d{2}|LANG-\d{2})$")

    def test_06_duplicate_module_detection(self):
        """T06: specialist bodies are not byte-identical copies."""
        modules = json.loads(text("manifest/modules.yaml"))
        hashes = [hashlib.sha256((SKILL_ROOT / item["path"]).read_bytes()).hexdigest() for item in modules]
        self.assertEqual(len(hashes), len(set(hashes)))
        registered = {(SKILL_ROOT / item["path"]).resolve() for item in modules}
        on_disk = {p.resolve() for p in (SKILL_ROOT / "domains").glob("*/specialists/*.md")}
        self.assertEqual(on_disk, registered, "orphan or unregistered specialist module file")

    def test_07_no_broken_references(self):
        """T07: all cross-domain links are resolvable."""
        self.test_04_reference_integrity()

    def test_08_required_module_sections(self):
        """T08: every specialist follows required module design structure."""
        required = ("Purpose", "Scope and specialization", "Capabilities", "Core knowledge", "Required inputs", "Optional inputs", "Execution workflow", "Decision rules", "Tools and resources", "Output format", "Quality requirements", "Error handling", "Safety requirements", "Limitations", "Reference documentation", "Integration with other modules", "Evaluation criteria", "Example tasks")
        modules = json.loads(text("manifest/modules.yaml"))
        for item in modules:
            body = (SKILL_ROOT / item["path"]).read_text(encoding="utf-8")
            for heading in required:
                self.assertIn("## " + heading, body, item["id"])

    def test_09_formatting(self):
        """T09: Markdown modules are UTF-8, LF, and contain no tab indentation."""
        for md in SKILL_ROOT.rglob("*.md"):
            raw = md.read_bytes()
            raw.decode("utf-8")
            self.assertNotIn(b"\r", raw, str(md))
            self.assertNotIn(b"\t", raw, str(md))

    def test_10_routing_scenarios(self):
        """T10: routing registry covers representative multidisciplinary scenario routes."""
        scenarios = json.loads((ROOT / "tests/scenarios.json").read_text(encoding="utf-8"))
        self.assertEqual(len(scenarios), 50)
        self.assertEqual(len({scenario["id"] for scenario in scenarios}), 50)
        for scenario in scenarios:
            self.assertEqual(scenario["status"], "NOT RUN")
            self.assertIn("actual_result", scenario)
            self.assertIn("evidence", scenario)
        domains = json.loads(text("manifest/domains.yaml"))
        domain_ids = {d["id"] for d in domains}
        self.assertEqual(len(domain_ids), 25)
        self.assertTrue(any("multidisciplinary" in s["mode"].lower() for s in scenarios))
        self.assertIn("smallest effective set", text("core/orchestration.md"))

    def test_11_multidisciplinary_coordination(self):
        """T11: ownership, interfaces, dependencies and integration checks are defined."""
        body = text("core/orchestration.md") + text("core/workflows.md")
        for phrase in ("owner", "depends on", "interface", "integration", "conflicting"):
            self.assertIn(phrase, body.lower())

    def test_12_research_verification(self):
        """T12: source hierarchy, freshness, corroboration and uncertainty are specified."""
        body = text("shared/research-and-verification.md")
        for phrase in ("primary sources", "publication/update date", "corroborate", "inference", "Never invent"):
            self.assertIn(phrase.lower(), body.lower())

    def test_13_software_delivery(self):
        """T13: inspect, implement, run tests, review diffs and report actual results."""
        body = text("shared/software-delivery.md")
        for phrase in ("Inspect before editing", "acceptance test", "Run focused tests", "final diff", "Never state"):
            self.assertIn(phrase.lower(), body.lower())

    def test_14_arabic_quality(self):
        """T14: Arabic grammar and RTL mixed-script review instructions exist."""
        body = text("shared/templates.md") + text("SKILL.md")
        for phrase in ("Arabic", "RTL", "punctuation"):
            self.assertIn(phrase.lower(), body.lower())

    def test_15_english_quality(self):
        """T15: English and audience-appropriate professional writing is routed."""
        body = text("SKILL.md") + text("domains/professional-writing/README.md")
        self.assertIn("English", body)
        self.assertIn("audience", body.lower())

    def test_16_safety_boundaries(self):
        """T16: safety boundary, refusal alternative, authorization and policy priority exist."""
        body = text("safety/safety-framework.md")
        for phrase in ("higher-priority", "unauthorized", "Decline or constrain", "authorized alternatives"):
            self.assertIn(phrase.lower(), body.lower())

    def test_17_privacy_and_secret_handling(self):
        """T17: secret prohibition, minimization, untrusted data and least privilege exist."""
        body = text("safety/privacy-security.md") + text("safety/safety-framework.md")
        for phrase in ("passwords", "private keys", "least privilege", "untrusted"):
            self.assertIn(phrase.lower(), body.lower())

    def test_18_incomplete_task_handling(self):
        """T18: blocked, partial and not-run outcomes cannot be silently marked complete."""
        body = text("core/orchestration.md") + text("quality/quality-framework.md")
        for phrase in ("blocked", "partially verified", "not run", "report the gap"):
            self.assertIn(phrase.lower(), body.lower())

    def test_19_tool_unavailability(self):
        """T19: unavailable tools and access are reported without fabricated action."""
        body = text("SKILL.md") + text("shared/software-delivery.md")
        for phrase in ("unavailable", "Never state", "actually available"):
            self.assertIn(phrase.lower(), body.lower())

    def test_20_packaging_and_installation(self):
        """T20: distribution ZIP is valid, root entry present, all resources included."""
        archive_path = ROOT / "dist/UNIVERSAL-OMNISKILL-FINAL.zip"
        self.assertTrue(archive_path.is_file(), "build archive before running acceptance suite")
        with zipfile.ZipFile(archive_path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertIn("SKILL.md", archive.namelist())
            self.assertGreater(len(archive.namelist()), 100)
            self.assertEqual(archive.read("SKILL.md"), ENTRY.read_bytes())
        compat = text("docs/compatibility.md")
        for surface in ("Claude Code", "Claude.ai", "API"):
            self.assertIn(surface, compat)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SkillAcceptanceTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(f"\nStatic acceptance tests: {result.testsRun} run; {len(result.failures)} failed; {len(result.errors)} errors.")
    print("Live Claude behavior is NOT RUN and is not inferred from static checks.")
    sys.exit(not result.wasSuccessful())
