class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        vals = {}
        for num in nums:
            if num in vals:
                vals[num]+=1
            else:
                vals[num]=1
        k_arr= set(sorted(vals.values(), reverse=True)[:k])
        return [key for key,val in vals.items() if val in k_arr]
       
