"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        clones = {}

        def dfs(cur):
            if cur not in clones:
                clones[cur] = Node(cur.val)
                copy = clones[cur]
                for nei in cur.neighbors:
                    copy.neighbors.append(dfs(nei))
            return clones[cur]

        return dfs(node)