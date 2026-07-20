# Memory Curation Rules

Use these rules to keep Hellbender memory compact and useful.

## Promote To Shared Memory If

- the lesson applies across projects
- the mistake is costly and likely to recur
- the fix is stable and reusable

## Keep In Project Memory If

- the lesson depends on a specific code stack such as CP2K or a specific ML launcher
- the lesson depends on one project's file layout or resource profile
- the lesson is only useful for one scientific or engineering workflow

## Merge Rule

- Merge repeated lessons into one generalized entry.
- Prefer one good rule over many similar anecdotes.

## Exclude Rule

Exclude anything too specific to be worth future context:
- job IDs
- exact timestamps
- single failed commands unless they define a stable anti-pattern
- isolated one-off accidents without reuse value
