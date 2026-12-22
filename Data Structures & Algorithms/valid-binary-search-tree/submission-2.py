# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root or (not root.left and not root.right):
            return True
        
        queue = deque()
        queue.append((TreeNode(float('-inf')), root, TreeNode(float('inf'))))
        while queue:
            left_b, node, right_b = queue.popleft()
            if not (left_b.val < node.val < right_b.val):
                return False
            if node.left:
                queue.append((left_b, node.left, node))
            if node.right:
                queue.append((node, node.right, right_b))
        return True