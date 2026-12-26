"""Validate pull request details, protected paths, and changed solution syntax."""

import json
import os
import re
import subprocess
import sys
import tokenize
from pathlib import Path


MAINTENANCE_LABEL = "maintainer-approved-arena-change"
REQUIRED_FIELDS = (
    "Full Name",
    "College Roll Number",
    "GitHub Username",
    "Challenges Solved",
)
FIELD_PATTERN = re.compile(
    r"^\s*[-*]\s*\*\*(Full Name|College Roll Number|GitHub Username|Challenges Solved):\*\*\s*(.*?)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
DESCRIPTION_PROMPT = "Briefly explain the changes you have made and the errors you have corrected."


def load_event() -> dict:
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        raise RuntimeError("GITHUB_EVENT_PATH is not set.")
    with Path(event_path).open(encoding="utf-8") as event_file:
        return json.load(event_file)


def changed_paths(base_sha: str, head_sha: str) -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--no-renames", "--name-only", "-z", f"{base_sha}...{head_sha}"],
        check=True,
        stdout=subprocess.PIPE,
    )
    return [
        os.fsdecode(path)
        for path in result.stdout.split(b"\0")
        if path
    ]


def validate_description(body: str) -> list[str]:
    errors = []
    values = {
        match.group(1).casefold(): match.group(2).strip()
        for match in FIELD_PATTERN.finditer(body)
    }

    for field in REQUIRED_FIELDS:
        if not values.get(field.casefold()):
            errors.append(f"Fill in the '{field}' field in the pull request description.")

    description_match = re.search(
        r"(?ims)^##\s+Description\s*$\n(.*?)(?=^##\s+|\Z)",
        body,
    )
    description = description_match.group(1).strip() if description_match else ""
    description = description.replace(DESCRIPTION_PROMPT, "").strip()
    if not description:
        errors.append("Add a brief explanation under the 'Description' heading.")

    return errors


def validate_solution_files(paths: list[str]) -> list[str]:
    errors = []
    solution_files = [
        path
        for path in paths
        if path.startswith("SOLUTIONS/") and path.casefold().endswith(".py")
    ]

    if not solution_files:
        print("No changed Python files under SOLUTIONS/; syntax check skipped.")
        return errors

    for path in solution_files:
        file_path = Path(path)
        if not file_path.is_file():
            continue
        try:
            with tokenize.open(file_path) as source_file:
                source = source_file.read()
            compile(source, path, "exec", dont_inherit=True)
        except (SyntaxError, UnicodeError, OSError) as error:
            errors.append(f"Invalid Python file {path!r}: {error}")
        else:
            print(f"Syntax OK: {path}")

    return errors


def validate_arena_paths(paths: list[str], labels: set[str]) -> list[str]:
    protected_changes = [path for path in paths if path.startswith("arena/")]
    if not protected_changes:
        print("No original arena files were changed.")
        return []

    if MAINTENANCE_LABEL in labels:
        print(
            f"Maintainer override '{MAINTENANCE_LABEL}' found; "
            "allowing changes to arena/."
        )
        return []

    return [
        "Original challenge files under arena/ cannot be changed in participant PRs: "
        + ", ".join(repr(path) for path in protected_changes)
        + f". A maintainer can approve an intentional change by adding "
        f"the '{MAINTENANCE_LABEL}' label."
    ]


def main() -> int:
    event = load_event()
    pull_request = event.get("pull_request")
    if not isinstance(pull_request, dict):
        raise RuntimeError("The workflow did not receive a pull_request event.")

    base_sha = pull_request["base"]["sha"]
    head_sha = pull_request["head"]["sha"]
    paths = changed_paths(base_sha, head_sha)
    labels = {
        label["name"]
        for label in pull_request.get("labels", [])
        if isinstance(label, dict) and isinstance(label.get("name"), str)
    }

    errors = []
    errors.extend(validate_description(pull_request.get("body") or ""))
    errors.extend(validate_arena_paths(paths, labels))
    errors.extend(validate_solution_files(paths))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print("Pull request validation failed.", file=sys.stderr)
        return 1

    print("Pull request details, protected paths, and changed solution syntax are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
