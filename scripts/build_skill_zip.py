#!/usr/bin/env python3
"""Build and validate the standalone Claude skill upload ZIP."""

import re
import sys
import zipfile
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "UNIVERSAL-OMNISKILL" / "SKILL.md"
ARCHIVE_PATH = ROOT / "dist" / "UNIVERSAL-OMNISKILL-FINAL.zip"
EXPECTED_NAME = "universal-omniskill"
REQUIRED_CONTENT = (
    "# UNIVERSAL OMNISKILL",
    "## 3. Core domain registry",
    "## 10. Professional boundaries and safety",
    "## 13. Adaptive expansion",
)


def parse_skill(path):
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", content, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter")

    metadata = yaml.safe_load(match.group(1))
    if not isinstance(metadata, dict):
        raise ValueError("YAML frontmatter must be a mapping")

    allowed_fields = {
        "name",
        "description",
        "license",
        "allowed-tools",
        "metadata",
        "compatibility",
    }
    unsupported_fields = set(metadata) - allowed_fields
    if unsupported_fields:
        raise ValueError(
            "Unsupported frontmatter field(s): "
            + ", ".join(sorted(unsupported_fields))
        )

    name = metadata.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("name must be lowercase kebab-case")
    if len(name) > 64:
        raise ValueError("name must be at most 64 characters")
    if name != EXPECTED_NAME:
        raise ValueError(f"expected skill name {EXPECTED_NAME!r}, got {name!r}")

    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("description must be a non-empty string")
    if len(description) > 1024:
        raise ValueError("description must be at most 1024 characters")
    if "<" in description or ">" in description:
        raise ValueError("description cannot contain angle brackets")

    markdown = content[match.end():]
    if not markdown.strip():
        raise ValueError("Markdown body is empty")
    missing_content = [item for item in REQUIRED_CONTENT if item not in markdown]
    if missing_content:
        raise ValueError("required skill content is missing: " + ", ".join(missing_content))

    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", markdown):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        local_path = (path.parent / target.split("#", 1)[0]).resolve()
        if not local_path.is_file():
            raise ValueError(f"broken local Markdown reference: {target}")

    return content, metadata


def build_and_validate():
    if not SKILL_PATH.is_file():
        raise FileNotFoundError(f"missing primary skill: {SKILL_PATH}")

    content, metadata = parse_skill(SKILL_PATH)
    ARCHIVE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(ARCHIVE_PATH, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("SKILL.md", content)

    with zipfile.ZipFile(ARCHIVE_PATH, "r") as archive:
        entries = archive.namelist()
        if entries != ["SKILL.md"]:
            raise ValueError(f"archive must contain only root SKILL.md, found: {entries}")
        if archive.testzip() is not None:
            raise ValueError("archive CRC check failed")
        extracted = archive.read("SKILL.md").decode("utf-8")
        if extracted != content:
            raise ValueError("extracted SKILL.md differs from source")
        extracted_path = ARCHIVE_PATH.parent / ".universal-omniskill-validation.md"
        try:
            extracted_path.write_text(extracted, encoding="utf-8")
            parse_skill(extracted_path)
        finally:
            extracted_path.unlink(missing_ok=True)

    print("PASS: YAML frontmatter parses")
    print(f"PASS: valid skill name: {metadata['name']}")
    print(f"PASS: description present ({len(metadata['description'])} characters)")
    print("PASS: Markdown content and internal references validated")
    print("PASS: archive contains exactly one root entry: SKILL.md")
    print("PASS: ZIP integrity and content extraction verified")
    print(f"ARCHIVE: {ARCHIVE_PATH}")
    print(f"SIZE: {ARCHIVE_PATH.stat().st_size} bytes")


if __name__ == "__main__":
    try:
        build_and_validate()
    except (OSError, ValueError, yaml.YAMLError, zipfile.BadZipFile) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
