class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        res = []
        q = deque()
        for a, b in prerequisites:
            adj[b].append(a)
            indeg[a] += 1
        for i in range(n):
            if indeg[i] == 0:
                res.append(i)
                q.append(i)
        while q:
            node = q.popleft()
            for nei in adj[node]:
                indeg[nei] -= 1
                if indeg[nei] == 0 and nei not in res:
                    res.append(nei)
                    q.append(nei)

        print(f"Result: {res}")
        return res if len(res) == n else []