"""Banking system. Start with README.md, then levels/level_1.md."""

from typing import List, Optional, Tuple


class BankingSystem:
    def __init__(self):
        pass

    def create_account(self, timestamp: int, account_id: str) -> bool:
        pass

    def deposit(self, timestamp: int, account_id: str, amount: int) -> Optional[int]:
        pass

    def transfer(self, timestamp: int, source_account_id: str, target_account_id: str, amount: int) -> Optional[int]:
        pass
