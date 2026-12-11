#!/usr/bin/env python3
"""Build and validate a modular, standalone Agent Skill ZIP using stdlib only."""
import json
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".claude/skills/universal-omniskill"
ARCHIVE_PATH = ROOT / "dist/UNIVERSAL-OMNISKILL-FINAL.zip"
EXPECTED_NAME = "universal-omniskill"
REQUIRED_CONTENT = (
    "# Universal Omniskill",
    "## Operating loop",
    "## Progressive-disclosure routing",
    "## Quality and safety gates",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def parse_skill(path):
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", content, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter")
    fields = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid metadata line: {line}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    if set(fields) != {"name", "description"}:
        raise ValueError("frontmatter must contain only required name and description fields")
    name, description = fields["name"], fields["description"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise ValueError("name must be lowercase kebab-case and at most 64 characters")
    if name != EXPECTED_NAME:
        raise ValueError(f"expected skill name {EXPECTED_NAME!r}, got {name!r}")
    if not description or len(description) > 1024 or "<" in description or ">" in description:
        raise ValueError("description must be non-empty, at most 1024 characters, and contain no angle brackets")
    body = content[match.end():]
    missing = [item for item in REQUIRED_CONTENT if item not in body]
    if missing:
        raise ValueError("required skill content is missing: " + ", ".join(missing))
    return content, fields


def validate_links(root, files):
    known = {path.resolve() for path in files}
    failures = []
    for md in (p for p in files if p.suffix.lower() == ".md"):
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            target = target.strip()
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            resolved = (md.parent / clean).resolve()
            if resolved not in known and not resolved.is_dir():
                failures.append(f"{md.relative_to(root)} -> {target}")
    if failures:
        raise ValueError("broken local references:\n" + "\n".join(failures))


def build_and_validate():
    entry = SKILL_ROOT / "SKILL.md"
    if not entry.is_file():
        raise FileNotFoundError(f"missing project skill: {entry}")
    source_files = sorted(p for p in SKILL_ROOT.rglob("*") if p.is_file())
    if any(p.suffix.lower() in {".pyc", ".pyo"} or "__pycache__" in p.parts for p in source_files):
        raise ValueError("generated Python cache files must not be packaged")
    content, metadata = parse_skill(entry)
    validate_links(SKILL_ROOT, source_files)
    for manifest in ("domains.yaml", "modules.yaml", "capabilities.yaml"):
        try:
            json.loads((SKILL_ROOT / "manifest" / manifest).read_text(encoding="utf-8"))
        except Exception as exc:
            raise ValueError(f"invalid JSON-compatible YAML manifest {manifest}: {exc}") from exc

    ARCHIVE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ARCHIVE_PATH, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in source_files:
            archive.write(path, path.relative_to(SKILL_ROOT).as_posix())

    with zipfile.ZipFile(ARCHIVE_PATH, "r") as archive:
        names = archive.namelist()
        if names.count("SKILL.md") != 1 or "SKILL.md" not in names:
            raise ValueError("archive must contain a root-level SKILL.md exactly once")
        if len(names) != len(set(names)) or any(PurePosixPath(name).is_absolute() or ".." in PurePosixPath(name).parts for name in names):
            raise ValueError("archive contains duplicate or unsafe paths")
        if archive.testzip() is not None:
            raise ValueError("archive CRC check failed")
        extracted = archive.read("SKILL.md").decode("utf-8")
        if extracted != content:
            raise ValueError("packaged entrypoint differs from source")
        for path in source_files:
            relative = path.relative_to(SKILL_ROOT).as_posix()
            if archive.read(relative) != path.read_bytes():
                raise ValueError(f"packaged file differs from source: {relative}")

    print("PASS: skill frontmatter and required metadata constraints")
    print(f"PASS: valid skill name: {metadata['name']}")
    print("PASS: all local Markdown links and JSON-compatible YAML manifests validated")
    print(f"PASS: packaged {len(source_files)} source files with root-level SKILL.md")
    print("PASS: ZIP paths, CRC, and packaged source bytes verified")
    print(f"ARCHIVE: {ARCHIVE_PATH}")
    print(f"SIZE: {ARCHIVE_PATH.stat().st_size} bytes")


if __name__ == "__main__":
    try:
        build_and_validate()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
