class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        vals = {} 
        length = len(nums)
        forward = [1]
        backward = [1]
        for i in range(1,length):
            forward.append(nums[i-1]*forward[i-1])
            backward.append(nums[length-i]*backward[i-1])
        return [f*b for f,b in zip(forward,reversed(backward))]

        