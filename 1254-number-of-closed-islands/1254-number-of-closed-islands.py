class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        ans = 0
        m = len(grid)
        n = len(grid[0])

        def dfs(i,j):
            grid[i][j] = 1
            closed = True
            if i==0 or i==m-1 or j==0 or j==n-1:
                closed = False
            for x,y in dirs:
                ni = i+x
                nj = j+y
                if 0<=ni<m and 0<=nj<n and grid[ni][nj]==0:
                    if not dfs(ni,nj):
                        closed = False
            return closed
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    if dfs(i,j):
                        ans += 1
        
        return ans