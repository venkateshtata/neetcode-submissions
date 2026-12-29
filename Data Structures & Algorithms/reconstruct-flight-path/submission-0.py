from collections import defaultdict
from typing import List

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        graph = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        stack = ["JFK"]
        route = []

        while stack:
            current = stack[-1]

            if graph[current]:
                next_airport = graph[current].pop()
                stack.append(next_airport)

            else:
                stack.pop()
                route.append(current)

        return route[::-1]
        