class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        vals = {}
        for i, num in enumerate(nums):
            if target-num in vals:
                return [vals[target-num],i]
            vals[num] = i
        return -1