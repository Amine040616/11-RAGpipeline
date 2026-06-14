# ─────────────────────────────────────────────────────────────────────────────
# system_metrics.py
#
# Responsibilities:
#   • Measure latency and performance
# ─────────────────────────────────────────────────────────────────────────────

import time


class SystemMetrics:

    def __init__(self):
        self.start_time = None

    def start(self):
        self.start_time = time.time()

    def end(self):
        return time.time() - self.start_time