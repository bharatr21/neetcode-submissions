# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preidx = inidx = 0
        n = len(inorder)
        def build(lim):
            nonlocal preidx, inidx
            if preidx >= n: return None
            if inorder[inidx] == lim:
                inidx += 1
                return None
            root = TreeNode(preorder[preidx])
            preidx += 1
            root.left = build(root.val)
            root.right = build(lim)
            return root

        return build(float("inf"))