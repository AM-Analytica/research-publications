#!/usr/bin/env python3
"""
AI Engineering Playbook — Validation Script

Validates:
  1. YAML syntax of registry.yaml
  2. Unique registry IDs
  3. Registry source files and sections exist
  4. Metadata consistency (required fields present)
  5. Policy hierarchy is documented
  6. Conflicting or duplicate requirements
  7. Documentation completeness (all top-level files present)
  8. Secret scanning (no common secret patterns)

Usage: python validate.py [playbook-root]
"""

import os
import re
import sys

REQUIRED_TOP_LEVEL = [
    "README.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "registry.yaml",
    ".gitignore",
]

REQUIRED_DIRS = [
    "policies",
    "standards",
    "workflows",
    "templates",
    "adapters",
    "profiles",
]

REQUIRED_FIELDS = [
    "id",
    "name",
    "version",
    "description",
    "scope",
    "status",
    "classification",
    "source",
    "section",
]

VALID_CLASSIFICATIONS = {"mandatory", "recommended"}

SECRET_PATTERNS = [
    r"(?i)AKIA[0-9A-Z]{16}",
    r"(?i)sk-[a-zA-Z0-9]{20,}",
    r"(?i)ghp_[a-zA-Z0-9]{36}",
    r"(?i)gho_[a-zA-Z0-9]{36}",
    r"(?i)-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"(?i)xox[bap]-[a-zA-Z0-9-]+",
    r"(?i)AIza[0-9A-Za-z\-_]{35}",
]


def find_playbook_root():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.path.dirname(os.path.abspath(__file__))


def validate_yaml(root):
    """Validate YAML syntax."""
    import yaml

    registry_path = os.path.join(root, "registry.yaml")
    if not os.path.exists(registry_path):
        return False, [f"registry.yaml not found at {registry_path}"]

    with open(registry_path, "r", encoding="utf-8") as f:
        try:
            data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            return False, [f"YAML syntax error: {e}"]

    return data, []


def validate_unique_ids(data):
    """Check all registry IDs are unique."""
    errors = []
    seen = {}

    for category in ["policies", "standards", "workflows"]:
        for item in data.get(category, []):
            item_id = item.get("id", "")
            if item_id in seen:
                errors.append(f"Duplicate ID: {item_id} (also in {seen[item_id]})")
            seen[item_id] = category

    return errors


def validate_source_references(data, root):
    """Check that every source file and section exists."""
    errors = []

    for category in ["policies", "standards", "workflows"]:
        for item in data.get(category, []):
            source = item.get("source", "")
            section = item.get("section", "")
            item_id = item.get("id", "unknown")

            if not source:
                errors.append(f"{item_id}: missing source field")
                continue

            source_path = os.path.join(root, source)
            if not os.path.exists(source_path):
                errors.append(f"{item_id}: source file not found: {source}")
                continue

            if section:
                with open(source_path, "r", encoding="utf-8") as f:
                    content = f.read()
                # Look for section heading containing the section ID
                pattern = re.compile(
                    r"^##.*" + re.escape(section), re.MULTILINE
                )
                if not pattern.search(content):
                    errors.append(
                        f"{item_id}: section '{section}' not found in {source}"
                    )

    return errors


def validate_metadata(data):
    """Check all required fields are present and valid."""
    errors = []

    for category in ["policies", "standards", "workflows"]:
        for item in data.get(category, []):
            item_id = item.get("id", "unknown")

            for field in REQUIRED_FIELDS:
                if field not in item:
                    errors.append(f"{item_id}: missing required field '{field}'")
                elif not item[field]:
                    errors.append(f"{item_id}: empty field '{field}'")

            classification = item.get("classification", "")
            if classification and classification not in VALID_CLASSIFICATIONS:
                errors.append(
                    f"{item_id}: invalid classification '{classification}' "
                    f"(must be one of: {', '.join(VALID_CLASSIFICATIONS)})"
                )

    return errors


def validate_hierarchy(root):
    """Check policy hierarchy is documented in README."""
    errors = []
    readme_path = os.path.join(root, "README.md")

    if not os.path.exists(readme_path):
        errors.append("README.md not found")
        return errors

    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()

    if "Policy Hierarchy" not in content and "policy hierarchy" not in content.lower():
        errors.append("Policy hierarchy not documented in README.md")

    if "Semantic Versioning" not in content and "semantic versioning" not in content.lower():
        if "Versioning" not in content and "versioning" not in content.lower():
            errors.append("Versioning scheme not documented in README.md")

    return errors


def validate_documentation(root):
    """Check all required top-level files and directories exist."""
    errors = []

    for f in REQUIRED_TOP_LEVEL:
        if not os.path.exists(os.path.join(root, f)):
            errors.append(f"Missing required file: {f}")

    for d in REQUIRED_DIRS:
        if not os.path.isdir(os.path.join(root, d)):
            errors.append(f"Missing required directory: {d}")

    return errors


def validate_no_secrets(root):
    """Scan all text files for common secret patterns."""
    errors = []
    secret_regex = [re.compile(p) for p in SECRET_PATTERNS]

    for dirpath, dirnames, filenames in os.walk(root):
        # Skip .git
        if ".git" in dirpath:
            continue

        for filename in filenames:
            if filename.endswith((".md", ".yaml", ".yml", ".py", ".txt")):
                filepath = os.path.join(dirpath, filename)
                try:
                    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                    for pattern in secret_regex:
                        match = pattern.search(content)
                        if match:
                            errors.append(
                                f"Potential secret in {filepath}: "
                                f"pattern '{match.group()[:20]}...'"
                            )
                except Exception:
                    pass

    return errors


def validate_conflicts(data):
    """Check for conflicting or duplicate requirements by ID prefix."""
    errors = []
    # Check no two items with same ID already handled by validate_unique_ids
    # Here we check that items with similar names are not duplicates
    seen_names = {}
    for category in ["policies", "standards", "workflows"]:
        for item in data.get(category, []):
            name = item.get("name", "").lower()
            item_id = item.get("id", "unknown")
            if name in seen_names:
                errors.append(
                    f"Duplicate name '{item.get('name')}': "
                    f"{item_id} and {seen_names[name]}"
                )
            seen_names[name] = item_id
    return errors


def main():
    root = find_playbook_root()
    all_errors = []

    # 1. YAML syntax
    data, yaml_errors = validate_yaml(root)
    all_errors.extend(yaml_errors)

    if not data:
        print("FATAL: Could not load registry.yaml")
        for e in all_errors:
            print(f"  ERROR: {e}")
        sys.exit(1)

    # 2. Unique IDs
    all_errors.extend(validate_unique_ids(data))

    # 3. Source references
    all_errors.extend(validate_source_references(data, root))

    # 4. Metadata consistency
    all_errors.extend(validate_metadata(data))

    # 5. Policy hierarchy
    all_errors.extend(validate_hierarchy(root))

    # 6. Conflicting/duplicate requirements
    all_errors.extend(validate_conflicts(data))

    # 7. Documentation completeness
    all_errors.extend(validate_documentation(root))

    # 8. Secret scanning
    all_errors.extend(validate_no_secrets(root))

    # Summary
    total_items = sum(
        len(data.get(c, [])) for c in ["policies", "standards", "workflows"]
    )

    print(f"Playbook root: {root}")
    print(f"Registry version: {data.get('version', 'unknown')}")
    print(f"Registered items: {total_items}")
    print(f"  Policies: {len(data.get('policies', []))}")
    print(f"  Standards: {len(data.get('standards', []))}")
    print(f"  Workflows: {len(data.get('workflows', []))}")
    print()

    if all_errors:
        print(f"VALIDATION FAILED — {len(all_errors)} error(s):")
        for e in all_errors:
            print(f"  ERROR: {e}")
        sys.exit(1)
    else:
        print("VALIDATION PASSED — all checks passed.")
        sys.exit(0)


if __name__ == "__main__":
    main()