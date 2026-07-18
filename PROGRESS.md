# PROGRESS.md

## 2026-07-19 — Harness init

- Repo scaffolded: `pyproject.toml`, `requirements.txt`, `.python-version` (3.13.5).
- Package layout under `src/sommelier/` with 6 layers (types, backend, workload,
  search, objective, runtime), each a stub sufficient to exercise the full
  orchestration loop end to end.
- `tests/test_smoke.py` runs the real loop (fake backend, fixed-batch-size search
  strategy) through `sommelier.runtime.loop.run` and asserts a non-empty frontier
  comes out. Passing.
- `scripts/check_layering.py` enforces forward-only layer imports; wired into
  `scripts/check.py` alongside pytest.
- Nothing real yet: no vLLM backend, no actual workload distributions, no real
  search algorithm (BayesOpt or otherwise), no CLI. All of that is feature work,
  not harness init.

## Next up

First feature: a vLLM backend implementing `sommelier.backend.base.Backend` that
actually launches a server and returns real latency/throughput numbers for one
fixed config. See `features.json`.
