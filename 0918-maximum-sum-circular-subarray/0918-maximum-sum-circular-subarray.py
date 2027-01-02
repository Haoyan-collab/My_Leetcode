class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        max_arr = -float('inf')
        min_arr = float('inf')
        n = len(nums)
        dp_min = [float('inf')] * n
        dp_max = [-float('inf')] * n

        dp_min[0] = nums[0]
        dp_max[0] = nums[0]

        for i in range(1,n):
            dp_max[i] = max(dp_max[i-1]+nums[i], nums[i])
            dp_min[i] = min(dp_min[i-1]+nums[i], nums[i])
        
        max_cont = max(dp_max)
        if max_cont < 0:
            return max_cont
        max_notc = sum(nums) - min(dp_min)
        return max(max_cont, max_notc)