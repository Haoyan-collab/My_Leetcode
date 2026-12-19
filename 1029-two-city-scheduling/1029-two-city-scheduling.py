class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        diff = sorted(costs, key = lambda x: x[0]-x[1])
        print(diff)
        ans = 0
        n = len(costs)
        for i in range(n):
            if i < n//2:
                ans += diff[i][0]
            else:
                ans += diff[i][1]

        return ans

