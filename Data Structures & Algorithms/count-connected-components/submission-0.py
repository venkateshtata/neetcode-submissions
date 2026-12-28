class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        neighbours = [[] for i in range(n)]

        for a, b in edges:
            neighbours[a].append(b)
            neighbours[b].append(a)

        seen = set()

        count = 0

        for start in range(n):
            if start in seen:
                continue

            
            count+=1
            seen.add(start)
            queue = deque([start])

            while queue:
                node = queue.popleft()
                for nxt in neighbours[node]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)

        return count




        