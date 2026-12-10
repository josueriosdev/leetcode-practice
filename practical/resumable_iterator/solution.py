"""Resumable iterator. Start with README.md, then levels/level_1.md."""

from typing import Any, List


class ListIterator:
    def __init__(self, items: List[Any]):
        pass

    def __iter__(self):
        pass

    def __next__(self) -> Any:
        pass

    def get_state(self) -> Any:
        pass

    def set_state(self, state: Any) -> None:
        pass
