class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        vis = set()
        for a, b in prerequisites:
            adj[b].append(a)
            indeg[a] += 1
        q = deque()
        for i in range(n):
            if indeg[i] == 0:
                vis.add(i)
                q.append(i)
        while q:
            node = q.popleft()
            for nei in adj[node]:
                indeg[nei] -= 1
                if indeg[nei] == 0 and nei not in vis:
                    vis.add(nei)
                    q.append(nei)

        return len(vis) == n