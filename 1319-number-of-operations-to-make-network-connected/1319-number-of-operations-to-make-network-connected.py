class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        if n > len(connections)+1:
            return -1
        parent = [i for i in range(n)]
        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        
        def merge(a,b):
            pa = find(a)
            pb = find(b)
            if pa != pb:
                parent[pb] = pa
                return True
            return False
        
        ncnt = n
        for edges in connections:
            a,b = edges
            if merge(a,b):
                print(a,b)
                ncnt -= 1

        return ncnt-1