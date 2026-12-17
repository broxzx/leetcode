from collections import deque
from typing import List


class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        seen = set(deadends)
        if "0000" in seen:
            return -1

        queue = deque([("0000", 0)])
        seen.add("0000")

        while queue:
            cur, attempts = queue.popleft()
            if cur == target:
                return attempts

            for i in range(len(cur)):
                cur_char = int(cur[i])

                next_digit = (cur_char + 1) % 10
                forward_comb = cur[:i] + str(next_digit) + cur[i + 1:]
                if forward_comb not in seen:
                    queue.append((forward_comb, attempts + 1))
                    seen.add(forward_comb)

                prev_digit = (cur_char - 1) % 10
                backward_comb = cur[:i] + str(prev_digit) + cur[i + 1:]
                if backward_comb not in seen:
                    queue.append((backward_comb, attempts + 1))
                    seen.add(backward_comb)

        return -1
