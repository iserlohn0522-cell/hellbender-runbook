# Global Memory

Use this as the shared cross-project Hellbender memory.

Keep it short. Merge similar lessons. Preserve only high-reuse information.

The partition and scheduling notes below combine official rules with field-derived heuristics. Treat remembered values as hints, not guarantees; verify current limits and policy on the official site and with live SLURM commands before submission.

## Required Failure-Case Review

- Before preparing a new Hellbender task, submission, or retry, read the
  relevant shared lessons here and the matching cases in the project's
  `.hellbender-project-memory.md` and runbook. This also applies to familiar
  workloads; do not rely solely on recalled summaries.
- In the existing preparation record, identify the relevant cases and the
  corresponding checks or already-valid evidence. Reuse unchanged valid
  evidence; do not turn this into repeated review of unrelated cases or fixed
  scientific definitions. Case review is not execution authorization.
- After a failure, record the earliest confirmed stage, evidence, known versus
  unknown cause, and prevention or diagnostic step before the next attempt.
  Keep an untested correction open rather than calling it resolved.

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
- A package inventory, dependency-metadata check, or generic accelerator smoke
  does not establish coverage of lazy, optional workload dependencies. Verify
  the actual workload imports and construction path inside the exact runtime;
  reuse a valid check only while its relevant identity is unchanged. Use an
  authorized compute allocation when that check performs real computation.
- A multi-condition numerical guard must preserve which condition failed in
  a bounded failure receipt before cleanup. Distinguish loss validity,
  gradient presence/finiteness, and nonzero-gradient checks without publishing
  performance values. An opaque guard message does not establish overflow,
  OOM, bad data, or scientific failure and is not a reason to tune frozen
  numerical settings or repeat an unchanged job.
- Before jobs with large outputs, verify the actual run/publication filesystem
  quotas and free capacity against an explicit output budget. A writable small
  input directory or a remembered quota is not evidence that result publication
  will fit. Avoid default publication of large restart files into home storage.
- Treat computation, publication, parseability, and scientific acceptance as
  distinct outcomes. Exit traps must retain and propagate copy errors even when
  the scientific executable returns zero. A destination hash alone does not
  prove a complete copy: compare source/destination size and hash and run the
  required format checks before an atomic publication/ready marker.
- Never remove the complete source/scratch output after failed publication.
  Preserve it where policy permits and report recovery urgency; node-local
  scratch may be ephemeral. Do not release a dependent job from scheduler
  completion alone. Quota repair, cleanup, and retry remain separately scoped
  external actions rather than automatic consequences of diagnosis.
- A content-addressed verifier may require the release directory basename to
  equal its manifest identity. When that contract applies, hash-verify the
  pending inventory, atomically bind it to the absent identity directory, and
  run the canonical verifier there before publishing dependent inputs. Do not
  mistake a temporary-alias rejection for a content failure or repeat the same
  verifier route unchanged.
- Windows OpenSSH recursive harvest can fail on deeply nested paths after the
  remote job has completed. Use a temporary short local drive mapping or an
  equivalently bounded archive route, then compare the full remote/local
  relative-path and hash inventory. A partial local tree is not a compute
  failure and never justifies rerunning the job.

## Exclusions

Do not store:
- job IDs
- one-off timestamps
- individual node names
- raw stderr dumps
- conclusions that only matter for one project
