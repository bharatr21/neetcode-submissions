class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))
        pq = [(0, k)]
        vis = set()
        while pq:
            t1, v1 = heapq.heappop(pq)
            if v1 in vis:
                continue
            vis.add(v1)
            t = t1
            for v2, t2 in adj[v1]:
                if v2 not in vis:
                    heapq.heappush(pq, (t1 + t2, v2))

        return t if len(vis) == n else -1    

