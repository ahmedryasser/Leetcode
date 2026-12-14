class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        seen = {}
        seen[0] = -1
        total = 0
        count = 0
        for i,x in enumerate(nums):
            total = total+1 if x == 1 else total-1
            if total in seen:
                count = max(count, i - seen[total])
            else:
                seen[total] = i
        
        return count


