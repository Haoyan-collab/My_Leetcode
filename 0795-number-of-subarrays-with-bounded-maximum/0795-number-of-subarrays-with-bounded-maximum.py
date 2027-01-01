class Solution:
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:
        ans = 0
        l_max = -1
        l_min = -1
        ans = 0

        for i,num in enumerate(nums):
            if num > right:
                l_max = i
            if num >= left:
                l_min = i
            ans += max(0,l_min - l_max)
        
        return ans