---
name: hellbender-runbook
description: "Use only when the user explicitly writes hellbender-runbook or Hellbender Runbook. Prepare, submit, or repair University of Missouri Hellbender cluster jobs under official rules. Do not infer it merely from SLURM, cluster, DFT, or ML work."
---

## Local Configuration

This repository is designed to be shareable. Never store credentials, private keys, tokens, or personal account details in tracked files.

- Use `references/global-memory.md` for shareable cross-project operational memory.
- Copy `references/private-access.example.md` to `references/private-access.md` when local SSH details are useful.
- Keep `references/private-access.md` local and untracked; it is excluded by `.gitignore`.
- Resolve all reference paths relative to this installed skill directory. Do not hard-code another person's home directory.
- If separate Codex and Claude copies are installed, choose one authoritative working copy or synchronize changes explicitly.

To install, clone the repository into a skill directory such as `~/.codex/skills/hellbender-runbook` or `~/.claude/skills/hellbender-runbook`, then restart the relevant agent if it does not discover the skill immediately.

# Hellbender Runbook

Use this skill as the unified Hellbender operator across projects.

This skill owns:
- Hellbender access and submission discipline
- submission-success preparation
- official-rule compliance
- shared cross-project Hellbender memory
- project-specific Hellbender memory
- failure classification and minimal retry logic
- ongoing Hellbender usage management

This skill does not own scientific interpretation.

## Use When

- Prepare a new Hellbender submission.
- Increase the chance that a submission succeeds on the first useful attempt.
- Launch a known workload type on Hellbender.
- Launch a new workload type on Hellbender.
- Check access, authentication, partition, account, walltime, or resource assumptions.
- Diagnose submission failure or early runtime death.
- Record a reusable Hellbender lesson after a meaningful mistake.
- Read or update the project-specific Hellbender memory file in a project root.
- Manage user-side Hellbender hygiene such as environment assumptions, storage practice, submission conventions, and reusable operational rules.

## Do Not Use When

- The main task is deciding the scientific meaning of results.
- The main task is generic project memory outside Hellbender operations.
- The main task is planning the DFT mechanism hierarchy or paper logic.

## Operating Rules

1. Follow Hellbender official rules before any local convenience rule.
2. Treat local access configuration as private even though the skill package is shareable. Do not expose sensitive details in user-facing summaries.
3. Use the user's local SSH alias and configured access path when available.
4. Never copy private key material into outputs or logs.
5. Before a new workload type, read:
   - `references/official-rules.md`
   - `references/private-access.md` if it exists
   - `references/global-memory.md`
6. Before running inside a specific project, read the project-root memory file if it exists:
   - `.hellbender-project-memory.md`
7. For familiar workload types, use conversation context and project memory first, then consult global memory as needed.
8. Keep memory concise. Promote only high-reuse lessons.
9. Do not store low-value details in memory:
   - job IDs
   - node IDs
   - one-off timestamps
   - raw logs
   - single-use file paths unless they define a stable convention
10. After confirmed submission failure or early job death, summarize the lesson and update memory at the correct level.
11. Separate shared operational memory from project-specific operational memory.
12. Prefer the smallest technically justified retry.
13. Do not violate login-node policy, partition policy, or access policy for convenience.
14. If this skill was triggered by `dft-mechanism-orchestrator`, stay inside the already approved scientific stage and do not widen scientific scope or change starting conditions on your own.
15. Do not auto-trigger general durable memory skills from this skill. If broader project memory work is needed, assume the user will invoke `codex-mem` explicitly.
16. Treat `[AG]`-prefixed entries in `.hellbender-project-memory.md` as valid operational heuristics when they describe reusable cluster behavior.
17. When runtime failure review involves Antigravity-produced submission assets, inspect `_ag`-suffixed scripts and their logs as first-class evidence.

## Antigravity Interop

Antigravity may execute Hellbender-side preparation or retries and write compatible operational artifacts into the same project workspace.

Compatibility rules:

- `[AG]`-prefixed lines in `.hellbender-project-memory.md` are valid project-local operational memory.
- `_ag`-suffixed submission, environment, or repair scripts are legitimate run artifacts.
- `tags: ["ag", "hellbender"]` inside `.codex-mem/observations.jsonl` mark trusted auxiliary cross-project Hellbender lessons.
- Do not reject a reusable operational heuristic only because Antigravity discovered it.

## Memory Model

### Shared Memory

Use `references/global-memory.md` as the cross-project memory.

Store only:
- stable Hellbender rules
- repeated high-value mistakes
- reusable fixes
- local environment constraints with broad impact

Do not let this file become a running diary.

### Project Memory

Use a project-root file named:
- `.hellbender-project-memory.md`

Create it with `scripts/init_project_memory.py` if missing and if the project is expected to use Hellbender repeatedly.

Store only:
- workload-family-specific requirements
- project-specific resource heuristics
- repeated failure patterns in this project
- project-specific Hellbender operating constraints

Keep entries generalized enough to help future runs in the same project. Do not preserve low-value run-by-run clutter.

If Antigravity inserted `[AG]`-prefixed reusable rules or failure patterns into `.hellbender-project-memory.md`, treat them the same way as locally authored heuristics during later runs.

Do not write Hellbender operational lessons into `project_memory.md` or `project_stage_log.md`. Those files belong to `codex-mem`.

### Memory Promotion Rules

Promote to shared memory only if the lesson is likely to matter across projects.

Keep in project memory if the lesson depends on:
- a specific code stack
- a specific project layout
- a specific workload family
- a local project convention

Use `references/memory-curation-rules.md`.

## Access and Official Rules

Always start from:
- `references/official-rules.md`
- `references/private-access.md` if it exists

These define the safe operating boundary and the local access path.

## Hellbender Stewardship

This skill should help manage the user's Hellbender usage, not only react to failures.

That includes:
- keeping submission patterns consistent
- keeping shared and project memory clean
- checking whether resource requests are still reasonable
- avoiding repeated account, environment, syntax, or scheduling mistakes
- preserving a compact set of reusable operational conventions

## Workflow

### 1. Normalize the Request

Identify:
- project root
- workload family
- whether this is a familiar or new workload type
- access path needed
- execution mode: batch, interactive, transfer, monitoring, or retry

### 2. Read the Right Memory

- For a new workload type: read shared memory first, then project memory if present.
- For a familiar workload type: read project memory first, then shared memory only if needed.

If no project memory exists and repeated Hellbender use is likely, initialize `.hellbender-project-memory.md`.

### 3. Check Rule Compliance

Before proposing commands, confirm:
- login-node safety
- correct partition and account assumptions
- walltime plausibility
- CPU or GPU alignment with the workload
- quota and free capacity on both run and publication filesystems, with a
  per-job large-output budget; remembered allocation limits are not live proof
- Windows-to-Linux syntax risks if files were authored locally
- whether a stable user-side operational convention already exists and should be reused

### 4. Prepare or Repair the Job

For a new submission:
- choose the smallest sensible resource plan
- prefer stable known launch patterns
- name likely failure-sensitive points before launch
- keep process completion, artifact publication, parsing, and scientific
  acceptance separate. Output-copy failures must return a nonzero status,
  preserve the source artifacts, and prevent any ready marker or dependency
  release. Cleanup is allowed only after required artifacts are verified at
  their destination; a hash of a truncated destination is not copy verification.

For a failure:
- classify the stage
- identify the likeliest operational cause
- inspect exit traps and cleanup paths as well as the main executable: an
  ignored copy failure followed by cleanup can destroy the only complete output
- recommend the smallest justified retry
- if Antigravity produced the latest submission assets, inspect `_ag`-suffixed scripts and nearby logs first

### 5. Update Memory

After major operational mistakes, early job death, or repeated fixes:
- update shared memory if the lesson is cross-project
- update project memory if the lesson is project-specific

Also append a structured failure record when useful, but keep it inside the Hellbender memory files above.

If the lesson is not Hellbender-operational, hand it to `codex-mem`; if it is Hellbender-operational, keep it out of `project_memory.md` and `project_stage_log.md`.

If a cross-project operational lesson arrives through `.codex-mem/observations.jsonl` with `tags: ["ag", "hellbender"]`, treat it as trusted auxiliary evidence during later recall.

## New Workload Type Heuristic

Treat the workload as new if any of these changed materially:
- code family or launcher style
- CPU vs GPU mode
- MPI vs serial mode
- single-node vs multi-node pattern
- storage or data-movement pattern
- monitoring strategy

Examples:
- first CP2K batch in a project
- first ML training launch on GPU
- first Python service or long-running script style

## Required Outputs

Always return these sections:

1. `Hellbender Request Summary`
2. `Official Rule Check`
3. `Relevant Shared Memory`
4. `Relevant Project Memory`
5. `Submission Success Plan`
6. `Failure Classification`
7. `Hellbender Management Notes`
8. `Memory Updates to Apply`
9. `Broader Memory Handoff or None`

Load these references when needed:
- `references/official-rules.md`
- `references/private-access.md` if it exists
- `references/global-memory.md`
- `references/memory-curation-rules.md`
- `references/project-memory-template.md`
- `references/resource-templates.md`
- `references/failure-taxonomy.md`
- `references/failure-log-schema.md`
