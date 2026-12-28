class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n+1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in edges:
            leader_a = find(a)
            leader_b = find(b)

            if leader_a == leader_b:
                return [a, b]

            parent[leader_b] = leader_a