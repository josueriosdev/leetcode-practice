"""Cloud file storage. Start with README.md, then levels/level_1.md."""

from typing import List, Optional, Tuple


class CloudStorage:
    def __init__(self):
        pass

    def add_file(self, name: str, size: int) -> bool:
        pass

    def get_file_size(self, name: str) -> Optional[int]:
        pass

    def delete_file(self, name: str) -> Optional[int]:
        pass
