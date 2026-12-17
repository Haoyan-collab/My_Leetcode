class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        sm = sum(stones)
        t = sm//2
        dp = [False] * (t+1)
        dp[0] = True
        for s in stones:
            for i in range(t,s-1,-1):
                dp[i] = dp[i] or dp[i-s]
        
        for i in range(t,-1,-1):
            if dp[i]:
                return sm - 2*i
        return 0