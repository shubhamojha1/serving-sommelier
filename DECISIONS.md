# DECISIONS.md

## 2026-07-19 — Initial harness setup

**Package management: plain pip + `requirements.txt`, no uv/poetry.**
Matches both sibling Python projects on this machine (helios, roofline). No reason
to introduce a third convention for one more repo.

**Python pin: 3.13.5 via `.python-version`, `requires-python = ">=3.11"` in pyproject.**
3.13.5 is what's actually installed on this machine. `>=3.11` in pyproject is a floor,
not a promise of testing on every version between.

**Test framework: pytest, configured in `pyproject.toml` (`pythonpath = ["src"]`).**
Same pattern as helios. `tests/` mirrors `src/sommelier/` module names.

**No linter yet.** Neither sibling project has one configured. Add ruff later if it
starts earning its keep — not before.

**Layering: `types -> backend -> workload -> search -> objective -> runtime`.**
Reasoning: `types` is the shared vocabulary (TrialConfig, TrialResult, WorkloadTrace,
ObjectiveSpec) everything else speaks in, so it depends on nothing. `backend` is the
interface to an external serving engine — it only needs to know the vocabulary, not
how the workload is generated or how search picks its next move. `workload` (trace
generation) and `search` (which config to try next) are the two components the
project's whole value rests on (see the project brief); both need `backend`'s
interface (search needs to know what a trial run returns; workload's traces are
consumed by trials) but not each other. `objective`/`frontier` scores and ranks
results after the fact, so it only needs `types`. `runtime` is the orchestration
loop and is the only layer allowed to see everything.

Enforced by `scripts/check_layering.py` (grep-based import check), wired into
`scripts/check.py`, rather than left as a comment agents will ignore.

**Backend interface is a stub (`Backend.run_trial`) with no real implementation yet.**
vLLM integration is the first feature, not part of harness init — this phase only
needs the interface to exist so the layering and the orchestration loop are real,
not so it actually launches a server.
