from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        elif len(grid[0]) == 1 and grid[0][0] == 0:
            return 1
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]
        queue = deque([(0, 0, 1)])

        m = len(grid)
        n = len(grid[0])
        grid[0][0] = 1

        def is_valid(dr, dc):
            return 0 <= dr < m and 0 <= dc < n and grid[dr][dc] == 0

        while queue:
            r, c, dist = queue.popleft()

            for d_r, d_c in directions:
                new_r = r + d_r
                new_c = c + d_c

                if is_valid(new_r, new_c):
                    if new_r == m - 1 and new_c == n - 1:
                        return dist + 1
                    grid[new_r][new_c] = 1
                    queue.append((new_r, new_c, dist + 1))

        return -1
