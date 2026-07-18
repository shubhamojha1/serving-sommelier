from sommelier.backend.base import Backend
from sommelier.runtime.loop import run
from sommelier.search.strategy import SearchStrategy
from sommelier.types import TrialConfig, TrialResult, WorkloadTrace
from sommelier.workload.trace import synthetic_trace


class _FakeBackend(Backend):
    def run_trial(self, config: TrialConfig, trace: WorkloadTrace) -> TrialResult:
        batch = config.knobs["batch_size"]
        return TrialResult(
            config=config,
            latency_p50_ms=100.0 / batch,
            latency_p99_ms=200.0 / batch,
            throughput_rps=float(batch),
            memory_headroom_gb=10.0 - batch,
        )


class _FixedBatchSizes(SearchStrategy):
    def __init__(self, batch_sizes: list[int]) -> None:
        self._remaining = list(batch_sizes)

    def next_config(self, history: list[TrialResult]) -> TrialConfig | None:
        if not self._remaining:
            return None
        return TrialConfig(knobs={"batch_size": self._remaining.pop(0)})


def test_loop_produces_a_nonempty_frontier():
    trace = synthetic_trace(num_requests=8, prompt_tokens=128, output_tokens=64)
    tracker = run(_FakeBackend(), _FixedBatchSizes([1, 2, 4]), trace)
    assert len(tracker.frontier) >= 1
