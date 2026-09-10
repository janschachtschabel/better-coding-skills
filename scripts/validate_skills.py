#!/usr/bin/env python3
"""Check this collection's metadata, self-contained references and context size."""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("Install validation dependencies: python -m pip install -r requirements-dev.txt")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from install import CORE, PREFIX, find_skills  # noqa: E402

MAX_BODY_WORDS = 800
MAX_DESCRIPTION_CHARS = 240


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise ValueError("Metadata keys must be strings")
        if key in mapping:
            raise ValueError(f"Duplicate metadata key: {key}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def read_skill(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError("Expected YAML frontmatter delimited by --- lines")
    meta = yaml.load(match.group(1), Loader=UniqueLoader)
    if not isinstance(meta, dict):
        raise ValueError("Frontmatter must be a mapping")
    return meta, match.group(2)


def links(text):
    # Ignore code examples; check Markdown inline links used by this collection.
    prose = re.sub(r"(?ms)^\s*`{3,}[^\n]*\n.*?^\s*`{3,}\s*$", "", text)
    return re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", prose)


def local_link_errors(path, boundary):
    errors = []
    for href in links(path.read_text(encoding="utf-8")):
        parsed = urlsplit(href)
        if parsed.scheme or href.startswith("#"):
            continue
        target = (path.parent / unquote(parsed.path)).resolve()
        try:
            target.relative_to(boundary.resolve())
        except ValueError:
            errors.append(f"{path}: link escapes package: {href}")
            continue
        if not target.exists():
            errors.append(f"{path}: missing link target: {href}")
    return errors


def validate_skill(path):
    errors = []
    try:
        meta, body = read_skill(path / "SKILL.md")
    except (ValueError, OSError, yaml.YAMLError) as exc:
        return [f"{path.name}: {exc}"], {}
    name = meta.get("name")
    description = meta.get("description")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"{path.name}: invalid name")
    elif name != path.name or len(name) > 64:
        errors.append(f"{path.name}: name must match folder and fit 64 characters")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{path.name}: non-empty description required")
    elif len(description) > MAX_DESCRIPTION_CHARS:
        errors.append(f"{path.name}: description exceeds {MAX_DESCRIPTION_CHARS} characters")
    metadata = meta.get("metadata", {})
    if not isinstance(metadata, dict) or metadata.get("version") != "3.0.0":
        errors.append(f"{path.name}: expected collection version 3.0.0")
    if not isinstance(metadata, dict) or metadata.get("license") != "Apache-2.0":
        errors.append(f"{path.name}: missing collection license")
    if set(meta) - {"name", "description", "metadata", "license", "allowed-tools"}:
        errors.append(f"{path.name}: unsupported frontmatter keys")
    words = len(body.split())
    if not body.strip() or words > MAX_BODY_WORDS:
        errors.append(f"{path.name}: body empty or exceeds {MAX_BODY_WORDS} words")
    if "[TODO:" in body:
        errors.append(f"{path.name}: unfinished scaffold placeholder")
    for document in path.rglob("*.md"):
        errors.extend(local_link_errors(document, path))
    # Every conditional reference must be discoverable directly from SKILL.md.
    entry_links = {(path / href.split("#")[0]).resolve() for href in links(body)
                   if not urlsplit(href).scheme}
    for reference in (path / "references").glob("*.md"):
        if reference.resolve() not in entry_links:
            errors.append(f"{path.name}: unlinked reference: {reference.name}")
    return errors, {"words": words, "bytes": (path / "SKILL.md").stat().st_size}


def validate_repo(root):
    errors = []
    try:
        skills = find_skills(root)
    except (ValueError, OSError) as exc:
        return [str(exc)], {}
    expected = {PREFIX + short for short in CORE + ("debug", "frontend")}
    if set(skills) != expected:
        errors.append("Expected exactly four core skills plus debug and frontend")
    stats = {}
    for name, path in skills.items():
        issues, stats[name] = validate_skill(path)
        errors.extend(issues)
    docs = list(root.glob("*.md")) + list((root / "docs").rglob("*.md"))
    for document in docs:
        errors.extend(local_link_errors(document, root))
    return errors, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args()
    errors, stats = validate_repo(args.root)
    for name, values in stats.items():
        print(f"{name}: {values.get('words', '?')} body words, {values.get('bytes', '?')} bytes")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if not errors:
        print(f"Validated {len(stats)} skills and local documentation links.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
