# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lca(self, root: TreeNode, p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
        if not root or root == p or root == q: return root
        if root.val > max(p.val, q.val): return self.lca(root.left, p, q)
        elif root.val < min(p.val, q.val): return self.lca(root.right, p, q)
        return root

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
        if not root: return root
        if not p: return q
        if not q: return p
        return self.lca(root, p, q)