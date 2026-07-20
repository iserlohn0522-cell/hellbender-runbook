# Global Memory

Use this as the shared cross-project Hellbender memory.

Keep it short. Merge similar lessons. Preserve only high-reuse information.

The partition and scheduling notes below combine official rules with field-derived heuristics. Treat remembered values as hints, not guarantees; verify current limits and policy on the official site and with live SLURM commands before submission.

## Stable Environment Constraints

- When the local environment is Windows and Hellbender is Linux, check path style, quoting, line endings, shell syntax, and launcher syntax before submission.
- Prefer a local SSH alias such as `hellbender` and the user's configured authentication flow; never assume another user's alias, username, or key path.
- Do not run real workloads on the login node. Use `sbatch` or an interactive allocation.

## Partition Selection Heuristics

- `interactive`: first choice for short, lightweight tests, parser checks, one-step smokes, and live debugging. The official maximum is currently `4:00:00`; observed queue behavior may make it the fastest path for small validation work, but priority is not guaranteed.
- `general`: default stable CPU batch path for longer non-GPU production jobs. The official maximum is currently two days.
- `requeue`: use only for unattended workloads that can restart or resume safely after preemption. The official maximum is currently two days. Confirm live preemption/requeue behavior before relying on it.
- `logical_cpu`: intended for workloads that benefit from hyperthreaded hardware. Field observations about priority or oversubscription can become stale, so confirm live configuration before using it as an alternative to `general` or `interactive`.
- `gpu`: use only when the workload uses a GPU for most of its runtime. Do not spend scarce GPU slots on CPU-only codes. The official maximum is currently two days.
- priority partitions: use only with confirmed authorization and the correct investor account/partition. The official maximum is currently 28 days.
- Re-check current partition limits with `sinfo -s` or `scontrol show partition <name>` before relying on remembered walltimes or queue behavior.

## Shared Operational Lessons

- When a submission file is authored on Windows, Bash syntax and line-ending mismatches are a common early failure source. Normalize before first submission of a new workload style.
- For unfamiliar workload types, do a small validation run before scaling resources.
- If a job dies almost immediately, summarize the operational cause and fix into memory instead of only retrying ad hoc.
- Treat structured failure logs as incident records, not as durable memory.

## Exclusions

Do not store:
- job IDs
- one-off timestamps
- individual node names
- raw stderr dumps
- conclusions that only matter for one project
