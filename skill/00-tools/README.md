# 00-tools — Tools to install

Just a list, not a skill: [`TOOLS.md`](TOOLS.md) records which
tools are used and at which stage/skill each one is used —
version, licence, install command, required/optional/concept-only
status, and measured VM status. No `result/`, `VERSION`, or
`CHANGELOG.md` here; changes to the list are logged in the
repository root `CHANGELOG.md`. [`ENGINE-MAP.md`](ENGINE-MAP.md)
also lives here for now: it is an inventory of the v1 engine
copies split per v2 stage, NOT canonical and not runnable
from v2. **SUPERSEDED 2026-12-28:** "pinned v1 stays the
executor" is dead text; the lawful episode 2+ renderer is
`render_frame_peta.py` [LOCKED Skipper 2026-12-28 07:03 WIB,
lima vonis], engine v1 is history/episode 1 only (see
ENGINE-MAP STATUS line).

One rule, one home: skill files keep the *why* (synthesis, rules);
`TOOLS.md` is the only *what to install* list. Setting up a
machine: read it top to bottom — base tools first, then only the
stages you will run. **Required** tools must be installed;
**Optional [TEST]** only when that trial runs; **Concept only**
entries are never installed for Atlas.

Position: setup, before the production stages (`01-script` …
`08-qc`). Full order: root `README.md`.
