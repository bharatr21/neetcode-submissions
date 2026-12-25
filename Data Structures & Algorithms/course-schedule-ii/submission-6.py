class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        outdeg = [0] * n
        res = []
        q = deque()
        for a, b in prerequisites:
            adj[b].append(a)
            indeg[a] += 1
            outdeg[b] += 1

        for i in range(n):
            if indeg[i] == 0:
                res.append(i)
                q.append(i)

        while q:
            node = q.popleft()
            for nei in adj[node]:
                indeg[nei] -= 1
                outdeg[node] -= 1
                if indeg[nei] == 0:
                    q.append(nei)
                    res.append(nei)
    
        return res if len(res) == n else []