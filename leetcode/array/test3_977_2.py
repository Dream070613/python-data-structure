# 双指针
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left = 0
        right = len(nums)-1
        i = len(nums)-1
        res = [0] * len(nums)
        while (left <= right):
            leftpow = nums[left] * nums[left]
            rightpow = nums[right] * nums[right]
            if leftpow <= rightpow:
                res[i] = rightpow
                right -= 1
            else:
                res[i] = leftpow
                left += 1
            i -= 1
        return res