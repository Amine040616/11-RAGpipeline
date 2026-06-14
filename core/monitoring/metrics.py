# ─────────────────────────────────────────────────────────────────────────────
# metrics.py
#
# Responsibilities:
#   • Collect runtime metrics for RAG pipeline
#   • Store timing + counters in memory
#   • Provide simple reporting interface
# ─────────────────────────────────────────────────────────────────────────────

import time
from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class MetricEntry:
    name: str
    start_time: float = field(default_factory=time.time)
    end_time: float | None = None

    def stop(self):
        self.end_time = time.time()

    @property
    def duration_ms(self) -> float:
        if self.end_time is None:
            return 0.0
        return round((self.end_time - self.start_time) * 1000, 2)


class MetricsStore:
    """
    In-memory metrics collector for debugging & monitoring.
    """

    def __init__(self):
        self.entries: Dict[str, MetricEntry] = {}

    def start(self, name: str):
        self.entries[name] = MetricEntry(name=name)

    def stop(self, name: str):
        if name in self.entries:
            self.entries[name].stop()

    def get(self, name: str) -> Dict[str, Any]:
        entry = self.entries.get(name)
        if not entry:
            return {}
        return {
            "name": entry.name,
            "duration_ms": entry.duration_ms,
        }

    def report(self) -> Dict[str, Any]:
        return {
            name: {
                "duration_ms": entry.duration_ms
            }
            for name, entry in self.entries.items()
        }


# Singleton instance
metrics = MetricsStore()