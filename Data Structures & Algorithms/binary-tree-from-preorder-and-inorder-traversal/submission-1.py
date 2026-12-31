# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    pre_idx = 0
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inmap = {val: idx for idx, val in enumerate(inorder)}
        n = len(inorder)
        def build(l, r):
            if l > r: return None
            val = preorder[self.pre_idx]
            mid = inmap[val]
            self.pre_idx += 1
            node = TreeNode(val)
            node.left = build(l, mid - 1)
            node.right = build(mid + 1, r)
            return node
        
        return build(0, n - 1)