from collections import deque
from typing import List


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        genes = ['A', 'C', 'G', 'T']
        queue = deque([(startGene, 0)])

        seen = set([startGene])
        while queue:
            cur, changes = queue.popleft()

            if cur == endGene:
                return changes

            for i in range(len(cur)):
                for gen in genes:
                    new_gen = cur[:i] + gen + cur[i + 1:]

                    if new_gen in bank and new_gen not in seen:
                        seen.add(new_gen)
                        queue.append((new_gen, changes + 1))

        return -1
