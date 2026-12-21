class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:
        n = days[-1]
        dp = [float('inf')] * (n+1)
        dp[0] = 0
        mp = {0:1,1:7,2:30}

        days = set(days)
        for i in range(1,n+1):
            if i not in days:
                dp[i] = dp[i-1]
            else:
                for j in range(3):
                    dp[i] = min(dp[i],dp[max(i-mp[j],0)]+costs[j])
        return dp[n]