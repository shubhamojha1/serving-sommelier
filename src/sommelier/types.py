"""Layer 0: shared data types. No imports from other sommelier layers."""

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class TrialConfig:
    """One point in the knob space (batch size, quantization, etc)."""

    knobs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class WorkloadTrace:
    """A sequence of requests to replay against a server."""

    requests: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class TrialResult:
    """Measured outcome of running one TrialConfig against one WorkloadTrace."""

    config: TrialConfig
    latency_p50_ms: float
    latency_p99_ms: float
    throughput_rps: float
    memory_headroom_gb: float
    accuracy: float | None = None


@dataclass(frozen=True)
class ObjectiveSpec:
    """What the search is optimizing for, e.g. minimize p99 latency subject to throughput floor."""

    minimize: str
    constraints: dict[str, float] = field(default_factory=dict)
