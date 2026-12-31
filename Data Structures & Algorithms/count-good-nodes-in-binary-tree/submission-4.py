# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    path_max = float("-inf")
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        def dfs(node):
            if not node: return 0
            prev_max = self.path_max
            self.path_max = max(self.path_max, node.val)
            res = (1 if node.val >= prev_max else 0) + dfs(node.left) + dfs(node.right)
            self.path_max = prev_max
            return res

        return dfs(root)