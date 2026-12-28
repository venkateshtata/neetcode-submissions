from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n-1:
            return False


        neighbors = [[] for i in range(n)]

        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)


        seen = {0}
        queue = deque([0])

        while queue:
            node = queue.popleft()
            for ne in neighbors[node]:
                if ne not in seen:
                    seen.add(ne)
                    queue.append(ne)

        return len(seen) == n
        
        