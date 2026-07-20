# Failure Log Schema

Append one JSON object per line.

This log is for structured incident tracking, not long-term memory. Promote only summarized, reusable lessons into shared or project memory.

## Required Fields

- `timestamp`
- `project`
- `job_id`
- `system`
- `calculation_type`
- `failure_stage`
- `symptom`
- `likely_cause`
- `retry_action`
- `status`

## Optional Fields

- `workdir`
- `input_signature`
- `resource_request`
- `stderr_hint`
- `lesson_candidate`
- `notes`

## Status Values

- `open`
- `retried`
- `resolved`
- `not-retried`
