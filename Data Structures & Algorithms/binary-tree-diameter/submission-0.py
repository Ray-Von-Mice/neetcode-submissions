# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        def getDepth(node):
            if node is None:
                return 0
            return 1 + max(getDepth(node.left), getDepth(node.right))
        diam = getDepth(root.left) + getDepth(root.right)
        stack, maxDiam = [(root, diam)], -1
        while stack:
            cur, diam = stack.pop()
            maxDiam = max(diam, maxDiam)
            if cur.left:
                stack.append((cur.left, getDepth(cur.left.left) + getDepth(cur.left.right)))
            if cur.right:
                stack.append((cur.right, getDepth(cur.right.left) + getDepth(cur.right.right)))
        return maxDiam