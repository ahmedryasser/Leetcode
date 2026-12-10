from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = defaultdict(int)
        seen[0]=1
        total = 0
        count = 0
        for x in nums:
            total +=x
            count+=seen[total-k]
            seen[total] +=1
        return count