"""Rate limiter. Start with README.md, then levels/level_1.md."""

from typing import Dict, Tuple


class FixedWindowLimiter:
    def __init__(self, limit: int, window: int):
        pass

    def allow(self, timestamp: int, client_id: str) -> bool:
        pass
