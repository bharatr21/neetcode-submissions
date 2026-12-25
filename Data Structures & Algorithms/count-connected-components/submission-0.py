class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        vis = set()
        res = 0
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(i):
            vis.add(i)
            for nei in adj[i]:
                if nei not in vis:
                    dfs(nei)
    
        for i in range(n):
            if i not in vis:
                res += 1
                dfs(i)
        
        return res