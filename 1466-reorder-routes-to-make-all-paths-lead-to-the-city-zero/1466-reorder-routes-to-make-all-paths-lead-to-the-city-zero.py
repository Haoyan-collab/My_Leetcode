from collections import defaultdict
class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = defaultdict(list)
        ans = 0
        visited = {0:1}
        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))
        
        def dfs(node):
            nonlocal ans
            for nxt,t in graph[node]:
                if nxt not in visited:
                    visited[nxt] = 1
                    ans += t
                    dfs(nxt)
        dfs(0)
        return ans
            
            