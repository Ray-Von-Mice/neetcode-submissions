# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # root is guaranteed -inf < root < +inf
        # root's left is guaranteed -inf < root.left < root
        # root's right is guaranteed root < root.right < +inf
        def validate(node, left_bdnry, right_bdnry):
            if not node:
                return True
            if not (left_bdnry.val < node.val < right_bdnry.val):
                return False
            # left subtree
            l_res = validate(node.left, left_bdnry, node)
            # right subtree
            r_res = validate(node.right, node, right_bdnry)
            return l_res and r_res
        
        return validate(root, TreeNode(float('-inf')), TreeNode(float('inf')))
        