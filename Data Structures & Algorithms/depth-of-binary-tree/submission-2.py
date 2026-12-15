# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        # BFS
        q, maxDepth = deque(), -1
        q.append(((root, 1)))
        while q:
            cur, depth = q.popleft()
            maxDepth = max(depth, maxDepth)
            if cur.left:
                q.append((cur.left, 1 + depth))
            if cur.right:
                q.append((cur.right, 1 + depth))
        
        return maxDepth
