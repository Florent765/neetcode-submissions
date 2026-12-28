class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]

        for source, dest, price in flights:
            adj[source].append((dest, price))
        
        distance = [[float('inf')] * (k + 5) for _ in range(n)]
        distance[src][0] = 0
        minHeap = [(0, src, -1)]

        while minHeap:
            cost, node, stops = heapq.heappop(minHeap)
            if dst == node:
                return cost
            
            if stops == k or distance[node][stops + 1] < cost:
                continue

            for dest, price in adj[node]:
                next_cost = cost + price
                next_stops = 1 + stops

                if distance[dest][next_stops + 1] > next_cost:
                    distance[dest][next_stops + 1] = next_cost
                    heapq.heappush(minHeap, (next_cost, dest, next_stops))

        return -1