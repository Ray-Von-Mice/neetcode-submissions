# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
    
        def getDepth(node):
            if node is None:
                return 0
            return 1 + max(getDepth(node.left), getDepth(node.right))
        
        def dfs(node):
            if node is None:
                return (0, True)
            left_HB = dfs(node.left)
            right_HB = dfs(node.right)
            balanced = left_HB[1] and right_HB[1] and (abs(left_HB[0] - right_HB[0]) <= 1)
            return (1 + max(getDepth(node.left), getDepth(node.right)), balanced)

        return dfs(root)[1]