# Private Access Example

Copy this file to `private-access.md` and fill in only the values needed on your machine. The copied file is excluded by `.gitignore` and must never be committed.

## Preferred Access Path

- SSH alias: `hellbender`
- Host name: `hellbender-login.rnet.missouri.edu`
- User: `<your-campus-sso>`
- Identity file: `<path-to-your-private-key>`
- `IdentitiesOnly`: `yes`

## Local Notes

- Prefer key-based login for off-campus access unless connected to the campus VPN.
- Never copy private key contents into this skill, logs, prompts, or outputs.
- If access fails, distinguish an SSH alias problem, key problem, VPN/off-campus policy problem, and cluster account or network problem before changing job files.
