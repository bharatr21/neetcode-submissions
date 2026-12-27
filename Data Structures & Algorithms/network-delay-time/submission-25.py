class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n+1)]
        local_times = [float("inf")] * (n + 1)
        res = -1
        for src, dest, time in times:
            adj[src].append((dest, time))
        # pq = [(k, 0)]
        # heapq.heapify(pq)
        q = deque()
        q.append((k, 0))
        local_times[k] = 0

        while q:
            #src, src_time = heapq.heappop(pq)
            src, src_time = q.popleft()
            if src_time > local_times[src]:
                continue
            for dest, time in adj[src]:
                if time + src_time >= local_times[dest]: # IMPORTANT! Don't push into queue again
                    continue
                local_times[dest] = time + src_time
                q.append((dest,local_times[dest]))
                #heapq.heappush(pq, (dest, local_times[dest]))
        
        print(f"Final times: {local_times}")
        for i in range(1, len(local_times)):      
            t = local_times[i]
            if t != float("inf"):
                res = max(res, t)
            else:
                return -1
        return res