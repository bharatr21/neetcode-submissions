# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        tmp = defaultdict(list)
        res = []
        if not root: return res
        q = deque()
        q.append((root, 0))
        n = 0
        while q:
            node, level = q.popleft()
            n = max(n, level)
            tmp[level].append(node.val)
            if node.left:
                q.append((node.left, level + 1))
            if node.right:
                q.append((node.right, level + 1))

        for i in range(n+1):
            res.append(tmp[i])
        return res
