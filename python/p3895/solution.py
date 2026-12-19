class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        count = 0
        for num in nums:
            while num >= 9:
                remainder = num % 10
                if remainder == digit:
                    count += 1
                num //= 10
            if num == digit:
                count += 1

        return count