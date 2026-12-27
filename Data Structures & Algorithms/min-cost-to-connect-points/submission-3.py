def manhattan(pt1, pt2):
    return abs(pt1[0] - pt2[0]) + abs(pt1[1] - pt2[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = defaultdict(list)
        vis = set()
        edges, res = 0, 0
        pq = [(0, 0)]
        for i in range(n):
            for j in range(i):
                pi, pj = points[i], points[j]
                dist = manhattan(pi, pj)
                adj[i].append((dist, j))
                adj[j].append((dist, i))

        while len(vis) < n:
            cost, i = heapq.heappop(pq)
            if i in vis: continue
            res += cost
            vis.add(i)
            for neicost, nei in adj[i]:
                heapq.heappush(pq, (neicost, nei))

        return res

