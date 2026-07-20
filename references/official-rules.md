# Official Rules

Last checked: 2026-07-20

Sources:
- Hellbender official docs: https://docs.itrss.umsystem.edu/pub/hpc/hellbender
- Hellbender cluster overview: https://hdl.handle.net/10355/97710

## Official-Safe Rules To Obey

- Hellbender uses SLURM. Use scheduler-driven execution for real workloads.
- Do not run compute jobs on the login node.
- Use an interactive allocation for interactive debugging or GUI work instead of the login node.
- Off-campus SSH access uses public-key authentication unless connected to campus VPN.
- Each user must use their own account; account sharing is prohibited.
- Use the `gpu` partition only for workloads that use a GPU for most of the run.
- Partition limits can change. Check current values with `scontrol show part <partition>`.
- Cluster-attached storage is not backed up by the operator. Do not treat it as the only copy of important data.

## Official Notes Worth Remembering

- Public quick-start guidance documents batch, interactive, browser, and Globus access paths.
- Current public limits are two days for `general`, `requeue`, `gpu`, and `logical_cpu`; four hours for `interactive`; and 28 days for authorized priority partitions. These values may evolve, so verify them live.
- Investor partitions may require explicit `--account` and partition selection.

## Local Operational Consequence

- Never trade compliance for convenience.
- If a local habit conflicts with official rules, the official rule wins.
