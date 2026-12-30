# silkcafe

_Last verified: 2026-12-06._

silkcafe is a repository that currently holds only a README (a title line) and an MIT LICENSE (2022, Tao Fruit). It has no application code yet, so what it does is not described anywhere in the repo.
Owned by the reserve unit (Commander cmd-reserve); the repo does not say otherwise.

## Build, test, run, ship

- Build: none. There is no Dockerfile, package file or build script.
- Test: none. The only test is `python3 -m pytest -q tests/test_claude_md.py`, which checks this file against the repo.
- Run: nothing to run yet.
- CI: no CI. There is no `.gitlab-ci.yml`, so no launch-sequence include and no pipeline runs on MRs. Say so on the MR and do not invent a pipeline.
- Deploy: none. No Argo CD application, namespace or k8s directory exists for this repo.
- Ship: Draft MR to `main` once the test passes, then review. `hyperharness ship` stops with `Missing CI config file` here, so mark the reviewed request ready and merge that exact head through the merge request API.

## Layout and traps

- `README.md`: title only. Expand it before adding anything that needs explaining.
- `LICENSE`: MIT. Keep it.
- `tests/`: the CLAUDE.md contract test. It is the one place that enforces this file's facts.
- Do not create `AGENTS.md`; this file is the single source for the repo.
- Keep this file under 40 lines and dated; update the "Last verified" line when you change a fact.

## Decisions that bind this repo

- No ADRs exist (no `docs/adr`). If one is added, list it here by number.

## Standards

- Fleet standards: `~/.claude/CLAUDE.md`. Ownership: hypervoid/hyperharness `src/hyperharness/prompts/ownership.md`. Do not copy either here.
- No secrets, client or employer material in this repo; names only.
