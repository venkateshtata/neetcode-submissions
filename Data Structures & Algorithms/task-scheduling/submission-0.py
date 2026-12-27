from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        heap = [-count for count in Counter(tasks).values()]
        heapq.heapify(heap)
        cooling = deque()
        time = 0

        while heap or cooling:
            time += 1

            if heap:
                left = heapq.heappop(heap) + 1
                if left < 0:
                    cooling.append((left, time + n))

            if cooling and cooling[0][1] == time:
                heapq.heappush(heap, cooling.popleft()[0])

        return time

        
        