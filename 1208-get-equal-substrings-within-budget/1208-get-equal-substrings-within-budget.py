class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        ans = 0
        l,r = 0,0
        n = len(t)
        while r < n:
            maxCost -= abs(ord(t[r])-ord(s[r]))
            while l<r and maxCost < 0:
                maxCost += abs(ord(t[l])-ord(s[l]))
                l += 1
            r += 1
            if maxCost >= 0:
                ans = max(ans, max(0,r-l))

        return ans