# Project Memory Template

Project-root filename:
- `.hellbender-project-memory.md`

Use this file for project-specific Hellbender operating knowledge.

## Project Scope

- project name
- main workload families on Hellbender
- expected partitions or hardware classes

## Stable Submission Rules

- launcher rules that repeatedly matter in this project
- shell, module, environment, or working-directory conventions

## Resource Heuristics

- CPU or GPU patterns that have proven reasonable
- memory heuristics
- walltime heuristics
- balance between faster deployment and larger reservations

## Failure Patterns and Fixes

- generalized failure pattern
- likely cause
- stable correction

## Examples Of Acceptable Project Memory

- CP2K DFT jobs in this project are CPU-oriented and should not inherit ML-style GPU assumptions.
- Similar runs in this project timed out under the previous walltime and should start from a longer request.
- Long Python training runs benefit from `python -u` in this project because more live logging is needed.

## Exclusions

- job IDs
- one-off path typos
- one-off timestamps
- raw logs
- details already captured in shared memory
