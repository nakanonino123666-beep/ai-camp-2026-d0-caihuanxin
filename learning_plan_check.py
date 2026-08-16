"""Validate that an agent-created class plan connects to the real course."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


REQUIRED_STAGE_FIELDS = (
    "purpose",
    "course_file",
    "action",
    "expected_result",
    "stop_condition",
    "minutes",
)
REQUIRED_PURPOSE_WORDS = ("data", "baseline", "candidate", "errors", "finish")


def validate_stage(stage: object, course_root: Path, number: int) -> list[str]:
    """Return clear problems found in one stage."""
    if not isinstance(stage, dict):
        return [f"Stage {number} is not a dictionary: {stage!r}"]
    errors: list[str] = []
    for field in REQUIRED_STAGE_FIELDS:
        value = stage.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            errors.append(f"Stage {number} missing required field: {field}")
    minutes = stage.get("minutes")
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes <= 0:
        errors.append(
            f"Stage {number} minutes must be a positive whole number, got {minutes!r}"
        )
    course_file = stage.get("course_file")
    if isinstance(course_file, str) and not (course_root / course_file).is_file():
        errors.append(f"Stage {number} course_file does not exist: {course_file}")
    return errors


def validate_plan(plan: object, course_root: Path) -> list[str]:
    """Return all structural and course-connection problems in one plan."""
    if not isinstance(plan, dict):
        return ["Plan must be a dictionary"]
    errors: list[str] = []
    day = plan.get("day")
    if not isinstance(day, str) or not day.strip():
        errors.append("Plan day must be a non-empty string")
    stages = plan.get("stages")
    if not isinstance(stages, list) or not stages:
        errors.append("Plan stages must be a non-empty list")
        return errors
    if len(stages) < 5:
        errors.append(f"Plan needs at least 5 stages, found {len(stages)}")
    for number, stage in enumerate(stages, start=1):
        errors.extend(validate_stage(stage, course_root, number))
    total_minutes = 0
    for stage in stages:
        if isinstance(stage, dict):
            minutes = stage.get("minutes")
            if isinstance(minutes, int) and not isinstance(minutes, bool):
                total_minutes += minutes
    if total_minutes > 180:
        errors.append(f"Total minutes {total_minutes} exceeds 180")
    purposes = " ".join(
        str(stage.get("purpose", ""))
        for stage in stages
        if isinstance(stage, dict)
    ).lower()
    for word in REQUIRED_PURPOSE_WORDS:
        if word not in purposes:
            errors.append(f"Plan purposes missing required word: {word}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a course learning plan")
    parser.add_argument("plan", type=Path)
    parser.add_argument("--course-root", required=True, type=Path)
    args = parser.parse_args()

    if not args.plan.is_file():
        raise FileNotFoundError(f"Plan file not found: {args.plan}")
    if not args.course_root.is_dir():
        raise FileNotFoundError(f"Course root not found: {args.course_root}")

    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    errors = validate_plan(plan, args.course_root.resolve())
    if errors:
        print("LEARNING PLAN CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("LEARNING PLAN CHECK PASSED")
    print(f"Day: {plan['day']}")
    print(f"Stages: {len(plan['stages'])}")
    print(f"Total minutes: {sum(stage['minutes'] for stage in plan['stages'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
