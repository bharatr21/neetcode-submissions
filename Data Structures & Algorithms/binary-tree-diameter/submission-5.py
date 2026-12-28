# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    res = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(node):
            if not node: return 0
            lh = height(node.left)
            rh = height(node.right)
            self.res = max(self.res, lh + rh)
            return 1 + max(lh, rh)

        if not root: return 0
        height(root)
        return self.res