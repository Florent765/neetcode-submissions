class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for ui, vi, ti in times:
            adj[ui].append((vi, ti))
        
        distances = [float('inf')] * (n + 1)
        distances[0] = 0
        distances[k] = 0

        processed = [False] * (n + 1)

        minHeap = [(0, k)]

        while minHeap:
            dist, u = heapq.heappop(minHeap)

            if processed[u]:
                continue
            
            processed[u] = True

            for v, t in adj[u]:
                new_dist = distances[u] + t
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    heapq.heappush(minHeap, (distances[v], v))
        
        return -1 if max(distances) == float('inf') else max(distances)