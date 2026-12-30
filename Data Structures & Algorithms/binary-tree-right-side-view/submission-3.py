# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        tmp = defaultdict(list)
        q = deque()
        q.append((root, 0, 0))
        n = 0
        while q:
            node, level, x = q.popleft()
            tmp[level].append((node.val, x))
            n = max(n, level)
            if node.left:
                q.append((node.left, level + 1, x - 1))
            if node.right:
                q.append((node.right, level + 1, x + 1))
        
        res = [v[-1][0] for k, v in tmp.items()]
        return res