#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmark" / "cases.yml"
STRUCTURES = ROOT / "skills" / "slop-cop" / "references" / "prose-structures.md"

RULE_IDS = {
    "manufactured-aphoristic-cadence",
    "manufactured-profundity",
    "rhetorical-uniformity",
    "forced-end-weighting",
    "manufactured-contrast",
    "abstract-agent-personification",
    "vague-evaluative-resolution",
    "unnecessary-cleft-construction",
    "unnecessary-abstraction",
}

CONTROL_TYPES = {
    "metaphor",
    "aphorism",
    "humor",
    "literary-device",
    "conditional",
    "meaningful-contrast",
}

ORIGINAL_FIXTURES = {
    "rhetoric-slack-summary-boundary": (
        "An AI summary of Slack needs a boundary a reader can inspect.",
        "AI-generated Slack summaries should specify which channels, threads "
        "and dates were included.",
    ),
    "rhetoric-architecture-arrow": (
        "The arrow between two boxes is where the architecture review gets useful.",
        "During architecture reviews, examine how systems integrate.",
    ),
    "rhetoric-draft-checking-contrast": (
        "A draft can take seconds to generate and still require a long afternoon "
        "of checking.",
        "Generating the draft is quick. Fact-checking it can take hours.",
    ),
    "rhetoric-savings-cell-aphorism": (
        "Leave the savings cell empty until there is a comparison worth putting there.",
        "Don't report cost savings until you have a comparable baseline.",
    ),
    "rhetoric-missing-conversation-resolution": (
        "If a decision depends on a conversation it did not receive, that is a "
        "reason to look further.",
        "Before relying on the AI's recommendation, check whether it had "
        "access to the relevant conversations.",
    ),
}


def scalar(block: str, field: str) -> str | None:
    match = re.search(rf"(?m)^    {re.escape(field)}:\s*([^\n]+)$", block)
    return match.group(1).strip() if match else None


def list_values(block: str, field: str) -> list[str]:
    match = re.search(
        rf"(?ms)^    {re.escape(field)}:\s*\n"
        r"(?P<body>(?:      - [^\n]+\n?)+)",
        block,
    )
    if not match:
        return []
    return [
        line.removeprefix("      - ").strip()
        for line in match.group("body").splitlines()
    ]


def folded_value(block: str, field: str) -> str | None:
    lines = block.splitlines()
    marker = f"    {field}: >-"
    try:
        start = lines.index(marker) + 1
    except ValueError:
        return None

    value_lines: list[str] = []
    for line in lines[start:]:
        if line.startswith("      "):
            value_lines.append(line[6:])
            continue
        if not line and value_lines:
            value_lines.append("")
            continue
        break

    return re.sub(r"\s+", " ", " ".join(value_lines)).strip()


text = CASES.read_text(encoding="utf-8")
structures = STRUCTURES.read_text(encoding="utf-8")
errors: list[str] = []

version_match = re.search(r"(?m)^version:\s*(\d+)\s*$", text)
if not version_match or version_match.group(1) != "2":
    errors.append("benchmark schema version must be 2")

parts = re.split(r"(?m)^  - id:\s*", text)[1:]
cases: list[tuple[str, str]] = []
for part in parts:
    case_id, separator, block = part.partition("\n")
    if not separator:
        errors.append("case is missing a body")
        continue
    cases.append((case_id.strip(), block))

case_ids = [case_id for case_id, _ in cases]
if len(case_ids) != len(set(case_ids)):
    errors.append("benchmark case IDs must be unique")
if len(cases) < 21:
    errors.append(f"expected at least 21 cases, found {len(cases)}")

covered_rules: set[str] = set()
covered_controls: set[str] = set()

for case_id, block in cases:
    beat = scalar(block, "beat")
    verdict = scalar(block, "expected_verdict")
    input_style = scalar(block, "input")
    if beat not in {"prose", "design", "code"}:
        errors.append(f"{case_id}: invalid or missing beat")
    if verdict not in {"PASS", "REVISE", "BLOCKER"}:
        errors.append(f"{case_id}: invalid or missing expected_verdict")
    if input_style not in {">-", "|"}:
        errors.append(f"{case_id}: input must use a block scalar")

    if beat == "prose":
        scope = scalar(block, "scope")
        if scope not in {"sentence", "paragraph", "document"}:
            errors.append(f"{case_id}: prose case needs a valid scope")

    category = scalar(block, "category")
    expected_rules = set(list_values(block, "expected_rules"))
    unknown_rules = expected_rules - RULE_IDS
    if unknown_rules:
        errors.append(
            f"{case_id}: unknown rule IDs: {', '.join(sorted(unknown_rules))}"
        )

    if category == "rhetorical-context":
        if not expected_rules:
            errors.append(f"{case_id}: rhetorical context case needs expected_rules")
        if scalar(block, "acceptable_rewrite") != ">-":
            errors.append(f"{case_id}: rhetorical context case needs acceptable_rewrite")
        covered_rules.update(expected_rules)

    if category == "rhetorical-negative-control":
        if scalar(block, "negative_control") != "true":
            errors.append(f"{case_id}: negative control must set negative_control: true")
        control_type = scalar(block, "control_type")
        if control_type not in CONTROL_TYPES:
            errors.append(f"{case_id}: invalid or missing control_type")
        else:
            covered_controls.add(control_type)
        if verdict != "PASS":
            errors.append(f"{case_id}: negative control must expect PASS")
        must_not_find = set(list_values(block, "must_not_find"))
        if not must_not_find:
            errors.append(f"{case_id}: negative control needs must_not_find")
        unknown_exclusions = must_not_find - RULE_IDS
        if unknown_exclusions:
            errors.append(
                f"{case_id}: unknown must_not_find rule IDs: "
                + ", ".join(sorted(unknown_exclusions))
            )

missing_rules = RULE_IDS - covered_rules
if missing_rules:
    errors.append(
        "missing positive coverage for rule IDs: "
        + ", ".join(sorted(missing_rules))
    )

missing_controls = CONTROL_TYPES - covered_controls
if missing_controls:
    errors.append(
        "missing negative controls: " + ", ".join(sorted(missing_controls))
    )

for rule_id in sorted(RULE_IDS):
    if f"`{rule_id}`" not in structures:
        errors.append(f"prose structures reference is missing `{rule_id}`")

case_map = dict(cases)
for case_id, (flagged, rewrite) in ORIGINAL_FIXTURES.items():
    block = case_map.get(case_id)
    if block is None:
        errors.append(f"missing required original fixture: {case_id}")
        continue
    if folded_value(block, "input") != flagged:
        errors.append(f"{case_id}: required flagged prose changed")
    if folded_value(block, "acceptable_rewrite") != rewrite:
        errors.append(f"{case_id}: required acceptable rewrite changed")

if errors:
    for error in errors:
        print(f"ERROR: {error}")
    sys.exit(1)

print(
    f"Benchmark schema validated {len(cases)} cases, "
    f"{len(covered_rules)} contextual rules, and "
    f"{len(covered_controls)} negative-control types."
)
