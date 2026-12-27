def manhattan(pt1, pt2):
    return abs(pt1[0] - pt2[0]) + abs(pt1[1] - pt2[1])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = defaultdict(list)
        vis = set()
        edges, res, node = 0, 0, 0
        dist = [float("inf")] * n
    
        while edges < n - 1:
            vis.add(node)
            nextn = -1
            for i in range(n):
                if i in vis: continue
                cur = manhattan(points[i], points[node])
                dist[i] = min(dist[i], cur)
                if nextn == -1 or dist[i] < dist[nextn]:
                    nextn = i
            res += dist[nextn]
            node = nextn
            edges += 1

        return res