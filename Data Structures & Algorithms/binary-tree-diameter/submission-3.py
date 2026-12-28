# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    heights = defaultdict(int)
    def height(self, root):
        if not root: return 0
        if self.heights[root] > 0: return self.heights[root]
        self.heights[root] = 1 + max(self.height(root.left), self.height(root.right))
        return self.heights[root]

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        lh = self.height(root.left)
        rh = self.height(root.right)
        return max(
            lh + rh,
            self.diameterOfBinaryTree(root.left),
            self.diameterOfBinaryTree(root.right)
        )