"""Job scheduler. Start with README.md, then levels/level_1.md."""

from typing import List, Optional


class WorkQueue:
    def __init__(self, max_attempts: int = 3):
        pass

    def add(self, timestamp: int, task_id: str) -> bool:
        pass

    def reserve(self, timestamp: int) -> Optional[str]:
        pass

    def complete(self, timestamp: int, token: str) -> bool:
        pass

    def fail(self, timestamp: int, token: str) -> bool:
        pass

    def status(self, task_id: str) -> Optional[str]:
        pass

    def task_of(self, token: str) -> Optional[str]:
        pass

    def dead_letter(self) -> List[str]:
        pass
