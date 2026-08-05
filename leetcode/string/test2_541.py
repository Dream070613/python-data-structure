class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        l = len(s)
        res = list(s)
        for i in range(0,l,2*k):
            res[i:i+k] = res[i:i+k][::-1]
        return "".join(res)