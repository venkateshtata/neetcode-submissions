import heapq
from typing import List

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        n = len(points)
        heap = [(0,0)]
        visited = set()
        total = 0


        while len(visited) < n:
            cost, current = heapq.heappop(heap)

            if current in visited:
                continue

            visited.add(current)
            total += cost

            x1, y1 = points[current]
            for nxt in range(n):
                if nxt not in visited:
                    x2, y2 = points[nxt]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(heap, (dist, nxt))

        return total
        