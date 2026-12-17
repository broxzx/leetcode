from collections import deque
from typing import List


class Solution:
    def highestPeak(self, mat: List[List[int]]) -> List[List[int]]:
        if not mat:
            return mat

        r = len(mat)
        c = len(mat[0])

        queue = deque([])
        seen = set()

        for i in range(r):
            for j in range(c):
                if mat[i][j] == 0:
                    queue.append((i, j, 1))
                    seen.add((i, j))

        while queue:
            r, c, dist = queue.popleft()
            for dx, dy in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                if not self.is_not_valid(r + dx, c + dy, mat, seen):
                    mat[r + dx][c + dy] = dist
                    queue.append((r + dx, c + dy, dist + 1))
                    seen.add((r + dx, c + dy))

        return mat

    def is_not_valid(self, i: int, j: int, mat: List[List[int]], seen):
        return i < 0 or j < 0 or i >= len(mat) or j >= len(mat[0]) or (i, j) in seen

