class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for fro, to, price in flights:
            adj[fro].append((price, to))
        pq = [(0, src, 0)]
        vis = set()
        while pq:
            cost, node, hops = heapq.heappop(pq)
            if hops > k + 1 or (node, hops) in vis:
                continue
            if node == dst:
                return cost
            vis.add((node, hops))
            for nex_cost, nex in adj[node]:
                heapq.heappush(pq, (cost + nex_cost, nex, hops + 1))

        return -1