"""200. Number of Islands
https://leetcode.com/problems/number-of-islands/
"""

from typing import Any
from typing import List, Optional
from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # we would like to use a type of explore, bfs is best here maining a queue 

        dirs = [(0,1),(0,-1), (1,0),(-1,0)]
        islandcount = 0
        rows = len(grid)
        cols = len(grid[0])    

        def bfs(r,c):
            # first thing we would like to do is create a q for htis
            q: deque[Any] = deque([(r,c)])
            grid[r][c] = '0'
            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r+dr, c+dc
                    if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == '0':
                        continue
                    grid[nr][nc] = '0'
                    q.append((nr, nc))
        count = 0
        # main loop running
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    count +=1 
                    bfs(r,c)
        return count