# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque


class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = ""
        if not root:
            return res
        q = deque()
        q.append(root)
        while q:
            node = q.popleft()
            if node:
                res = res + str(node.val) + ','
                q.append(node.left)
                q.append(node.right)
            else:
                res += '#,'
        return res

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        li = data.split(',')
        q = deque()
        root = TreeNode(int(li[0]))
        i = 1
        q.append(root)
        while q:
            node = q.popleft()
            if li[i]!='#':
                node.left = TreeNode(int(li[i]))
                q.append(node.left)
            i += 1
            if li[i]!='#':
                node.right = TreeNode(int(li[i]))
                q.append(node.right)
            i += 1
        return root
