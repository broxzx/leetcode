class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        return nums.append(nums.reverse())