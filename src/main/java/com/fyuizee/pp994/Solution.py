from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return grid

        r = len(grid)
        c = len(grid[0])
        queue = deque([])
        seen = set()
        res = -1
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        for i in range(r):
            for j in range(c):
                if grid[i][j] == 2:
                    queue.append((i, j, 0))
                    seen.add((i, j))

        def is_valid(dr, dc) -> bool:
            return 0 <= dr < r and 0 <= dc < c and (dr, dc) not in seen and grid[dr][dc] == 1

        while queue:
            i, j, t = queue.popleft()
            for dx, dy in directions:
                if is_valid(i + dx, j + dy):
                    grid[i + dx][j + dy] = 2
                    res = max(res, t + 1)
                    queue.append((i + dx, j + dy, t + 1))
                    seen.add((i + dx, j + dy))

        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1:
                    return -1

        return res
