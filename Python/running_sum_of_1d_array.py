from typing import List


class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        sums = []
        total = 0

        for num in nums:
            total += num
            sums.append(total)

        return sums
