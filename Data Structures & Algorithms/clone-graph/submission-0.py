"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        mp = {}
        q = deque()
        root = Node(node.val)
        mp[node] = root
        q.append(node)
        while q:
            v = q.popleft()
            for neigh in v.neighbors:
                if neigh not in mp:
                    temp = Node(neigh.val)
                    mp[neigh] = temp
                    q.append(neigh)
                mp[v].neighbors.append(mp[neigh])
        return root