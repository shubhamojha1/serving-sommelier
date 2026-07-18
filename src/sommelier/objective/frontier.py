"""Layer 4: objective scoring and Pareto frontier tracking.

May import types, backend, workload, search.
"""

from sommelier.types import TrialResult

# Metrics where lower is better vs higher is better.
_LOWER_IS_BETTER = {"latency_p50_ms", "latency_p99_ms"}
_HIGHER_IS_BETTER = {"throughput_rps", "memory_headroom_gb"}


def dominates(a: TrialResult, b: TrialResult) -> bool:
    """True if `a` is at least as good as `b` on every tracked metric, and strictly better on one."""
    metrics = _LOWER_IS_BETTER | _HIGHER_IS_BETTER
    at_least_as_good = True
    strictly_better = False
    for metric in metrics:
        av, bv = getattr(a, metric), getattr(b, metric)
        better = av < bv if metric in _LOWER_IS_BETTER else av > bv
        worse = av > bv if metric in _LOWER_IS_BETTER else av < bv
        if worse:
            at_least_as_good = False
        if better:
            strictly_better = True
    return at_least_as_good and strictly_better


class FrontierTracker:
    """Keeps the non-dominated set of trial results seen so far."""

    def __init__(self) -> None:
        self._frontier: list[TrialResult] = []

    def add(self, result: TrialResult) -> None:
        if any(dominates(other, result) for other in self._frontier):
            return
        self._frontier = [r for r in self._frontier if not dominates(result, r)]
        self._frontier.append(result)

    @property
    def frontier(self) -> list[TrialResult]:
        return list(self._frontier)
