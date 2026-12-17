from collections import deque
from typing import List


class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        entrance_row, entrance_col = entrance
        queue = deque([(entrance_row, entrance_col, 0)])

        m = len(maze)
        n = len(maze[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        maze[entrance_row][entrance_col] = '+'

        def is_finish(dr, dc) -> bool:
            return dr == 0 or dc == 0 or dr == m - 1 or dc == n - 1

        def is_valid(dr, dc):
            return 0 <= dr < m and 0 <= dc < n and maze[dr][dc] == '.'

        while queue:
            r, c, dist = queue.popleft()

            for di, dy in directions:
                new_r = r + di
                new_c = c + dy
                if is_valid(new_r, new_c):
                    if is_finish(new_r, new_c):
                        return dist + 1
                    maze[new_r][new_c] = '+'
                    queue.append((new_r, new_c, dist + 1))

        return -1


if __name__ == '__main__':
    sol = Solution()
    print(sol.nearestExit([["+", "+", ".", "+"], [".", ".", ".", "+"], ["+", "+", "+", "."]], [1, 2]))
