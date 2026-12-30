# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
        if not root: return root
        if not p: return q
        if not q: return p
        cur = root
        while cur:
            if cur.val < min(p.val, q.val):
                cur = cur.right
            elif cur.val > max(p.val, q.val):
                cur = cur.left
            else:
                return cur
        return None