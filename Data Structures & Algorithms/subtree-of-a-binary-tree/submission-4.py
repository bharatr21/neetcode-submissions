# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def sameTree(p, q):
    if not p and not q: return True
    if (not p and q) or (p and not q): return False
    return (p.val == q.val) and sameTree(p.left, q.left) and sameTree(p.right, q.right)

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return True if not subRoot else False
        if not subRoot: return True
        flag = False
        if root.val == subRoot.val:
            flag = flag or sameTree(root, subRoot)
        return flag or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)