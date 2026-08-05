class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        if len(s) <= 1:
            return False
        t = s[1:] + s[:-1]
        return t.find(s) != -1