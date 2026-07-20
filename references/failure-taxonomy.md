# Failure Taxonomy

Use this file to keep failure classification stable.

## Stages

### pre-submit
- malformed submission command
- missing files
- wrong path
- invalid environment module setup

### scheduler
- queue rejection
- account or partition issue
- pending behavior that indicates a request mismatch

### launch
- executable not found
- environment activation failure
- MPI launch failure before real computation

### runtime-scf
- SCF non-convergence
- electronic loop instability

### runtime-optimization
- ionic or geometry optimization stall
- line-search or update failure

### runtime-node
- node crash
- file system interruption
- external signal or node health issue

### timeout
- walltime exhausted

### memory
- out-of-memory or memory-kill signature

### postprocess
- analysis or file collection failure after main computation

### unknown
- use only when evidence is insufficient

## Classification Rule

Classify by the earliest confirmed failure stage, not the loudest downstream symptom.
