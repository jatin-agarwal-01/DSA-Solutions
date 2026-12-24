from typing import List


class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        streak = 0
        longest = 0

        for num in nums:
            if num == 1:
                streak += 1
                longest = max(longest, streak)
            else:
                streak = 0

        return longest
