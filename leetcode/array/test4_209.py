# 滑动窗口
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        right = 0
        l = len(nums)
        min_l = float('inf')
        sumpoint = 0
        while right<l:
            sumpoint += nums[right]
            while sumpoint>=target:
                min_l = min(min_l,right-left+1)
                sumpoint -= nums[left]
                left += 1
            right += 1
        return min_l if min_l!=float('inf') else 0