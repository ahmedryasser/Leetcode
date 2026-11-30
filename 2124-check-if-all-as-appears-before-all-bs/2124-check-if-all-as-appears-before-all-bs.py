class Solution:
    def checkString(self, s: str) -> bool:
        i=0
        arr = list(s)
        length = len(arr)
        while i<length and arr[i] == 'a':
            i+=1
        while i<length and arr[i] == 'b':
            i+=1
        return i == length
