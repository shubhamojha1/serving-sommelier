"""Layer 2: workload model. May import types and backend."""

from sommelier.types import WorkloadTrace


def synthetic_trace(num_requests: int, prompt_tokens: int, output_tokens: int) -> WorkloadTrace:
    """Placeholder trace generator: uniform requests, no burstiness yet."""
    requests = [
        {"prompt_tokens": prompt_tokens, "output_tokens": output_tokens}
        for _ in range(num_requests)
    ]
    return WorkloadTrace(requests=requests)
