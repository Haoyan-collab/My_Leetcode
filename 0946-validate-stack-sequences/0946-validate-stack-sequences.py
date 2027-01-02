class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        i,j = 0,0
        sta = []
        n = len(pushed)

        for i in range(n):
            sta.append(pushed[i])
            while sta and j < n and sta[-1] == popped[j]:
                sta.pop()
                j += 1
            
        
        return j == n
