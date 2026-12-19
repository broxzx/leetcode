from collections import defaultdict


class Solution:
    def smallestSubsequence(self, s: str) -> str:
        unique_chars = set()

        for s_char in s:
            unique_chars.add(s_char)

        res = s[0:len(unique_chars)]
        current = defaultdict(lambda: 0)

        for res_char in res:
            current[res_char] = current.get(res_char) + 1

        for i in range(len(unique_chars), len(s)):
