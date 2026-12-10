"""In-memory database. Start with README.md, then levels/level_1.md."""

from typing import List, Optional, Tuple


class InMemoryDB:
    def __init__(self):
        pass

    def set(self, timestamp: int, key: str, field: str, value: str) -> None:
        pass

    def get(self, timestamp: int, key: str, field: str) -> Optional[str]:
        pass

    def delete(self, timestamp: int, key: str, field: str) -> bool:
        pass

    def compare_and_set(self, timestamp: int, key: str, field: str, expected_value: str, new_value: str) -> bool:
        pass
