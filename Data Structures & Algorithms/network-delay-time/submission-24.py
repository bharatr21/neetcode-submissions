class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n+1)]
        local_times = [float("inf")] * (n + 1)
        res = -1
        adj=collections.defaultdict(list)
        for src, dest, time in times:
            adj[src].append((dest, time))
        pq = [(0,k)]
    
        local_times[k] = 0
        vis = set()
        t = 0
        while pq:
            src_time,src = heapq.heappop(pq)
            if src in vis:
                continue
            vis.add(src)
            t = max(t,src_time)
            for dest, time in adj[src]:
                if dest in vis:
                    continue
                new_time = time+src_time
                if new_time < local_times[dest]:

                #if time + src_time >= local_times[dest]: # IMPORTANT! Don't push into queue again
                 #   continue
                    local_times[dest] = time+src_time #min(local_times[dest],time + src_time)
                    heapq.heappush(pq, (local_times[dest], dest))

        print(vis)
        print(local_times)
        return t if len(vis) == n else -1
        
      