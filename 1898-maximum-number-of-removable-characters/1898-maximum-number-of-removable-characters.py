class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        ans = 0
        l,r = 0,len(removable)+1
        def fit(x):
            rem = set(removable[:x])
            j = 0
            for i in range(len(s)):
                if i in rem:
                    continue
                if j<len(p) and s[i]==p[j]:
                    j += 1
            return j == len(p)
        
        while l<r:
            m = (l+r)//2
            if fit(m):
                l = m+1
            else:
                r = m
        return l-1