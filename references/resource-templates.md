# Resource Templates

Use these as starting points, not promises.

## Small validation run

- Purpose: syntax check, environment check, tiny smoke test, first submission for a new workload style
- Walltime: short
- Cores or GPUs: minimal
- Memory: minimal to moderate
- Rule: use this before trusting a new launcher, new script, or Windows-authored submission file

## Standard CPU scientific batch

- Purpose: established CPU workload such as routine DFT, simulation, or analysis
- Walltime: moderate
- Cores: moderate and evidence-based
- Memory: moderate
- Rule: start from prior successful project memory when available

## Standard GPU Python or ML batch

- Purpose: established GPU workload where the GPU is used for the majority of runtime
- Walltime: moderate
- GPU count: minimal justified
- CPU and memory: enough to feed the GPU workload without obvious starvation
- Rule: if logs matter during long runs, consider unbuffered Python launch as a project-level rule

## Heavy production

- Purpose: expensive long runs, multi-node work, production training, large DFT campaigns, or jobs requiring extended walltime
- Walltime: high but justified
- Resources: only after smaller templates or prior evidence justify the scale
- Rule: explicitly balance queue delay against runtime need

## Adjustment Rules

- Increase walltime after timeout evidence.
- Increase memory after memory evidence.
- Reduce parallelism if scaling or launch behavior is unstable.
- Keep other settings fixed when isolating a failure cause.
- Re-check current partition limits with `scontrol show part <partition>` before assuming old limits still apply.
