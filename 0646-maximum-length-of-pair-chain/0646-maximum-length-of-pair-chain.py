class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs = sorted(pairs, key=lambda x:x[1])
        ans = 1
        _,r = pairs[0]
        n = len(pairs)
        max_r = r
        index = 1
        while index < n:
            while index < n and pairs[index][0]<=max_r:
                index += 1
            if index < n:
                ans += 1
                max_r = pairs[index][1]
            index += 1

        return ans 
