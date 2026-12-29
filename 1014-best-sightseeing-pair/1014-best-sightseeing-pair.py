class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        besti = 0
        n = len(values)
        ans = -float('inf')

        def score(i,j):
            return values[i]+i +values[j]-j

        for j in range(1,n):
            ans = max(ans,score(besti,j))
            if values[j]+j > values[besti]+besti:
                besti = j
        
        return ans

