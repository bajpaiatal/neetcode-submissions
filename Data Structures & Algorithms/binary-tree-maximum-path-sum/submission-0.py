# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        lMax = self.helper(root.left)
        rMax = self.helper(root.right)
        self.maxSum = max(self.maxSum, lMax+rMax+root.val)
        return max(max(lMax, rMax) + root.val, 0)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = float('-inf')
        if not root:
            return 0
        self.helper(root)
        return self.maxSum