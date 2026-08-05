class Solution:
    def getNext(self, next:List[int], s: str) -> None:
        j = -1
        next[0] = j
        for i in range(1,len(s)):
            while (s[i] != s[j+1]) and j>=0:
                j = next[j]
            if s[i] == s[j+1]:
                j += 1
            next[i] = j

    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) == 0:
            return 0
        next = [0] * len(needle)
        self.getNext(next,needle)
        j = -1
        for i in range(len(haystack)):
            while (haystack[i] != needle[j+1]) and j>=0:
                j = next[j]
            if haystack[i] == needle[j+1]:
                j += 1
            if j == len(needle)-1:
                return i-len(needle)+1
        return -1