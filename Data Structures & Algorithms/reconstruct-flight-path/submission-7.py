class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(deque)

        for fro, to in sorted(tickets):
            adj[fro].append(to)

        path = []

        def dfs(city):
            while adj[city]:
                dst = adj[city].popleft()
                dfs(dst)

            path.append(city)

        dfs("JFK")

        return path[::-1]