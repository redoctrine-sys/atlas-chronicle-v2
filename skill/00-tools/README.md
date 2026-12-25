# 00-tools — Tools to install

Just a list, not a skill: [`TOOLS.md`](TOOLS.md) records which
tools are used and at which stage/skill each one is used —
version, licence, install command, required/optional/concept-only
status, and measured VM status. No `result/`, `VERSION`, or
`CHANGELOG.md` here; changes to the list are logged in the
repository root `CHANGELOG.md`.

One rule, one home: skill files keep the *why* (synthesis, rules);
`TOOLS.md` is the only *what to install* list. Setting up a
machine: read it top to bottom — base tools first, then only the
stages you will run. **Required** tools must be installed;
**Optional [TEST]** only when that trial runs; **Concept only**
entries are never installed for Atlas.

Position: setup, before the production stages (`01-script` …
`08-qc`). Full order: root `README.md`.
