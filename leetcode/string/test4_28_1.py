class Solution:
    def getNext(self, next:List[int], s: str) -> None:
        j = 0
        next[0] = 0
        for i in range(1,len(s)):
            while (s[i] != s[j]) and j>0:
                j = next[j-1]
            if s[i] == s[j]:
                j += 1
            next[i] = j

    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) == 0:
            return 0
        next = [0] * len(needle)
        self.getNext(next,needle)
        j = 0
        for i in range(len(haystack)):
            while (haystack[i] != needle[j]) and j>0:
                j = next[j-1]
            if haystack[i] == needle[j]:
                j += 1
            if j == len(needle):
                return i-len(needle)+1
        return -1