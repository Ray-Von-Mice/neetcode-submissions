# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder: m -> l -> r; inorder: l -> m -> r
        if not preorder or not inorder:
            return None
        next_root = 0
        node_indexMp, i = {}, 0
        for node in inorder:
            node_indexMp[node] = i
            i += 1

        def buildTree(left, right):
            nonlocal next_root
            if left > right:
                return None
            
            root_val = preorder[next_root]
            root = TreeNode(root_val)
            mid = node_indexMp[root_val]
            next_root += 1
            root.left = buildTree(left, mid - 1)
            root.right = buildTree(mid + 1, right)
            return root


        n = len(inorder)
        return buildTree(0, n - 1)