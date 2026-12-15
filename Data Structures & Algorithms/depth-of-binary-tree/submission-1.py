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
        # DFS
        stack, maxDepth = [(root, 1)], -1
        while stack:
            cur, depth = stack.pop()
            maxDepth = max(depth, maxDepth)
            if cur.left:
                stack.append((cur.left, 1 + depth))
            if cur.right:
                stack.append((cur.right, 1 + depth))
        
        return maxDepth
