"""Parking lot. Start with README.md, then levels/level_1.md."""

from typing import Dict, List, Optional, Tuple


class ParkingLot:
    def __init__(self, spots: Dict[str, int]):
        pass

    def park(self, timestamp: int, vehicle_id: str, vehicle_type: str) -> Optional[str]:
        pass

    def leave(self, timestamp: int, ticket: str) -> bool:
        pass

    def available(self, size: str) -> int:
        pass
