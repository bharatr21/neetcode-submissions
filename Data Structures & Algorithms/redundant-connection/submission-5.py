class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj = defaultdict(list)
        def dfs(cur, target, vis):
            if cur == target:
                return True
            vis.add(cur)
            for nei in adj[cur]:
                if nei not in vis:
                    if dfs(nei, target, vis):
                        return True
            return False

        for a, b in edges:
            vis = set()
            if a in adj and b in adj and dfs(a, b, vis):
                return [a, b]
            
            adj[a].append(b)
            adj[b].append(a)
