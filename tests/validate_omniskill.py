import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "UNIVERSAL-OMNISKILL" / "SKILL.md"
SCENARIOS = ROOT / "tests" / "scenarios.json"


def fail(message):
    print(f"FAIL: {message}")
    return 1


def main():
    if not SKILL.is_file():
        return fail(f"missing primary skill: {SKILL}")

    text = SKILL.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) >= 500:
        print(f"WARN: SKILL.md has {len(lines)} lines; the official guide recommends under 500")

    frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not frontmatter:
        return fail("missing YAML frontmatter")

    metadata = frontmatter.group(1)
    name_match = re.search(r"^name:\s*(.+)$", metadata, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+)$", metadata, re.MULTILINE)
    if not name_match or not re.fullmatch(r"[a-z0-9-]+", name_match.group(1).strip()):
        return fail("name must be a lowercase hyphenated identifier")
    if name_match.group(1).strip() != "universal-omniskill":
        return fail("unexpected skill name")
    if not description_match or len(description_match.group(1).strip()) < 80:
        return fail("description must be a substantive trigger description")

    required_sections = [
        "## 1. Activation and understanding",
        "## 2. Execution modes",
        "## 3. Core domain registry",
        "## 4. Universal execution engine",
        "## 6. Research and knowledge integrity",
        "## 7. Software and project execution",
        "## 10. Professional boundaries and safety",
        "## 11. Quality control",
    ]
    missing = [section for section in required_sections if section not in text]
    if missing:
        return fail("missing required sections: " + ", ".join(missing))

    try:
        scenarios = json.loads(SCENARIOS.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"cannot read scenario matrix: {exc}")

    if len(scenarios) != 50:
        return fail(f"expected 50 scenarios, found {len(scenarios)}")

    ids = [item.get("id") for item in scenarios]
    if len(set(ids)) != 50 or any(not item_id for item_id in ids):
        return fail("scenario IDs must be unique and present")

    required_item_fields = {"id", "prompt", "domain", "mode", "route"}
    for item in scenarios:
        missing_fields = sorted(required_item_fields - item.keys())
        if missing_fields:
            return fail(f"{item.get('id','unknown')} missing fields: {missing_fields}")
        if not item["prompt"].strip():
            return fail(f"{item['id']} has an empty prompt")

    family_rows = re.findall(r"^\| ([^|]+) \|", text, re.MULTILINE)
    domains = [row.strip() for row in family_rows if row.strip() and "Family" not in row]
    if len(domains) != 15:
        return fail(f"expected 15 domain families, found {len(domains)}")

    modes = [
        "Expert", "Multidisciplinary", "Research", "Builder", "Creative",
        "Analyst", "Teacher", "Automation Architect", "Auditor", "Autonomous Project",
    ]
    missing_modes = [mode for mode in modes if f"**{mode}:**" not in text]
    if missing_modes:
        return fail("missing execution modes: " + ", ".join(missing_modes))

    print("PASS: primary SKILL.md exists")
    print("PASS: YAML frontmatter is valid")
    print(f"PASS: {len(domains)} domain families registered")
    print(f"PASS: {len(modes)} execution modes registered")
    print(f"PASS: {len(scenarios)} scenario records validated")
    print("NOTE: static validation; live Claude behavioral certification is not claimed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
