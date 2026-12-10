"""Stack trace events. Start with README.md, then levels/level_1.md."""

from typing import List, Sequence, Tuple

Sample = Tuple[float, List[str]]
Event = Tuple[str, float, str]


def to_events(samples: Sequence[Sample]) -> List[Event]:
    pass
