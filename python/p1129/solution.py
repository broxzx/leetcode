from collections import defaultdict, deque
from typing import List


class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        graph = defaultdict(lambda: defaultdict(list))

        red = 0
        blue = 1

        for a, b in redEdges:
            graph[red][a].append(b)

        for a, b in blueEdges:
            graph[blue][a].append(b)

        queue = deque([(0, red, 0), (0, blue, 0)])
        res = [float('inf')] * n
        res[0] = 0
        seen = {(0, red), (0, blue)}

        while queue:
            node, color, depth = queue.popleft()
            res[node] = min(res[node], depth)

            for n in graph[color][node]:
                if (n, 1 - color) not in seen:
                    queue.append((n, 1 - color, depth + 1))
                    seen.add((n, 1 - color))

        return [x if x != float('inf') else -1 for x in res]


if __name__ == '__main__':
    sol = Solution()
    print(sol.shortestAlternatingPaths(3, [[0, 1], [1, 2]], []))
