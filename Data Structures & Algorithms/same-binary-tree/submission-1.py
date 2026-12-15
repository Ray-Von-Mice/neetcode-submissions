# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # if not p and not q:
        #     return True
        # if (not p or not q) or p.val != q.val:
        #     return False
        sp, sq = [p], [q]
        while sp and sq:
            node_p, node_q = sp.pop(), sq.pop()
            if node_p is None and node_q is None:
                continue
            if node_p is None or node_q is None or node_p.val != node_q.val:
                return False
            # p subtree
            sp.append(node_p.left)
            sp.append(node_p.right)
            # q subtree
            sq.append(node_q.left)
            sq.append(node_q.right)
        return True
            