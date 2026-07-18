"""Layer 1: backend interface. May import types only."""

from abc import ABC, abstractmethod

from sommelier.types import TrialConfig, TrialResult, WorkloadTrace


class Backend(ABC):
    """Launch a server under a config, replay a trace, report measurements."""

    @abstractmethod
    def run_trial(self, config: TrialConfig, trace: WorkloadTrace) -> TrialResult: ...
