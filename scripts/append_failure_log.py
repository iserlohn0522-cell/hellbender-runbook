#!/usr/bin/env python3
"""Append a structured Hellbender failure entry to a JSONL registry."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


REQUIRED_FIELDS = [
    "project",
    "job_id",
    "system",
    "calculation_type",
    "failure_stage",
    "symptom",
    "likely_cause",
    "retry_action",
    "status",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", required=True, help="Path to the JSONL log file.")
    for field in REQUIRED_FIELDS:
        parser.add_argument(f"--{field.replace('_', '-')}", required=True)
    parser.add_argument("--workdir")
    parser.add_argument("--input-signature")
    parser.add_argument("--resource-request")
    parser.add_argument("--stderr-hint")
    parser.add_argument("--lesson-candidate")
    parser.add_argument("--notes")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    log_path = Path(args.log)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "project": args.project,
        "job_id": args.job_id,
        "system": args.system,
        "calculation_type": args.calculation_type,
        "failure_stage": args.failure_stage,
        "symptom": args.symptom,
        "likely_cause": args.likely_cause,
        "retry_action": args.retry_action,
        "status": args.status,
    }

    optional_fields = {
        "workdir": args.workdir,
        "input_signature": args.input_signature,
        "resource_request": args.resource_request,
        "stderr_hint": args.stderr_hint,
        "lesson_candidate": args.lesson_candidate,
        "notes": args.notes,
    }
    for key, value in optional_fields.items():
        if value:
            entry[key] = value

    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")

    print(f"Appended failure entry to {log_path}")


if __name__ == "__main__":
    main()
