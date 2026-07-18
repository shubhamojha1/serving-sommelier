# AGENTS.md

Empirical autotuner for LLM inference serving: given a model, GPU, workload trace,
and objective, it runs measured trials (real server launches, real traffic replay)
and returns a Pareto frontier of configs with the evidence behind each.

## First run

```
python -m venv venv
./venv/Scripts/python -m pip install -r requirements.txt -e .
./venv/Scripts/python scripts/check.py     # runs pytest + layering check
```

## Stack

- Python 3.13.5 (`.python-version`), plain pip + `requirements.txt` — no uv/poetry.
- pytest, config in `pyproject.toml` (`[tool.pytest.ini_options]`), tests under `tests/`
  mirroring `src/sommelier/` module names.
- No linter configured yet.

## Layering (enforced by `scripts/check_layering.py`, forward-only)

```
types -> backend -> workload -> search -> objective -> runtime
```

A module may import `sommelier.types` and any layer to its left, never to its right.
`scripts/check.py` fails the build on a violation — this is not a style suggestion.

## Hard constraints

1. Never commit `venv/` or other generated artifacts — see `.gitignore`.
2. Every change must pass `scripts/check.py` before commit.
3. New knobs/metrics go in `sommelier/types.py` first (layer 0) — don't smuggle
   ad-hoc dicts through the other layers.
4. The workload model and the search strategy are the intellectual core of this
   project (see project overview in git history / DECISIONS.md) — don't let either
   collapse into a stub while other layers get elaborate.
5. Backends (vLLM first) live behind `sommelier.backend.base.Backend` — the
   autotuner core must never import a specific backend directly.
6. One feature at a time (WIP=1) — see `features.json` for the scope surface and
   `PROGRESS.md` for what's actually done.
7. Don't add a new dependency for what stdlib or an already-installed package covers.
8. Don't git commit/push without being asked.

## More detail

See `DECISIONS.md` for why these choices were made and `PROGRESS.md` for current state.
