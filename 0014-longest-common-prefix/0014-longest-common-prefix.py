class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        target = strs[0]
        length = len(strs)
        if length == 1: return strs[0]
        final = float('inf')
        for word in strs:
            i=0
            for ch1,ch2 in zip(word,target):
                if ch1 != ch2:
                    break
                i+=1
            final = min(final,i)
        return target[:final]
