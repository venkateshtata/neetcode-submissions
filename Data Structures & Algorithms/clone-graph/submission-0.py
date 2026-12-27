"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        copies= {}

        def dfs(cur):

            if cur in copies:
                return copies[cur]

            copy = Node(cur.val)
            copies[cur] = copy

            for nb in cur.neighbors:
                copy.neighbors.append(dfs(nb))

            return copy

        return dfs(node) if node else None


        