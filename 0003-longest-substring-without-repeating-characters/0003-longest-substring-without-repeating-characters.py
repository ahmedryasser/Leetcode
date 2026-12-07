class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        vals = {}
        top = 0
        for r,ch in enumerate(s):
            if ch in vals and vals[ch] >= l:
                l=vals[ch]+1
            vals[ch]=r
            r+=1
            print(l,r,ch)
            top = max(r-l,top)
        return top
