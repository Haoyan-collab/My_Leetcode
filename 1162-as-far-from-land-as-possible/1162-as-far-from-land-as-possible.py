from collections import deque
class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        ans = -1
        q = deque()
        n = len(grid)
        land = 0
        for i in range(n):
            for j in range(n):
                if grid[i][j]==1:
                    q.append((i,j))
                    land+=1
        if not land or land==n**2:
            return -1
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            for _ in range(len(q)):
                i,j = q.popleft()
                for x,y in dirs:
                    ni = x+i
                    nj = y+j
                    if 0<=ni<n and 0<=nj<n and grid[ni][nj]==0:
                        grid[ni][nj]=1
                        q.append((ni,nj))
            ans += 1
        return ans
