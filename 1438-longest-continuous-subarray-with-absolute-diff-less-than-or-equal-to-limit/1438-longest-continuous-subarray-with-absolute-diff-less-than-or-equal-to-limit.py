from collections import deque
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        ans = 0
        n = len(nums)
        l,r = 0,0
        min_q = deque()
        max_q = deque()
        while r<n:
            while max_q and nums[r]>= nums[max_q[-1]]:
                max_q.pop()
            while min_q and nums[r]<= nums[min_q[-1]]:
                min_q.pop()
            min_q.append(r)
            max_q.append(r)
            while max_q and min_q and nums[max_q[0]] - nums[min_q[0]] > limit:
                if max_q[0] == l:
                    max_q.popleft()
                if min_q[0] == l:
                    min_q.popleft()
                l += 1
           
            r += 1
            ans = max(ans,r-l)
        
        return ans
