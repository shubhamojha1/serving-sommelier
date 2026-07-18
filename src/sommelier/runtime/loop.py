"""Layer 5: orchestration loop. May import any lower layer."""

from sommelier.backend.base import Backend
from sommelier.objective.frontier import FrontierTracker
from sommelier.search.strategy import SearchStrategy
from sommelier.types import WorkloadTrace


def run(backend: Backend, strategy: SearchStrategy, trace: WorkloadTrace) -> FrontierTracker:
    """pick a config -> run trial -> record -> repeat until strategy stops."""
    tracker = FrontierTracker()
    history = []
    while (config := strategy.next_config(history)) is not None:
        result = backend.run_trial(config, trace)
        history.append(result)
        tracker.add(result)
    return tracker
