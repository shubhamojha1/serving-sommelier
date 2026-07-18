"""Layer 3: search strategy. May import types, backend, workload."""

from abc import ABC, abstractmethod

from sommelier.types import TrialConfig, TrialResult


class SearchStrategy(ABC):
    """Decides which TrialConfig to try next given results seen so far."""

    @abstractmethod
    def next_config(self, history: list[TrialResult]) -> TrialConfig | None:
        """Return the next config to try, or None when the search is done."""
        ...
