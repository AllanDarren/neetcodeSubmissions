# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sameSubtree(self, p: Optional[TreeNode], q: Optional[TreeNode]):

        if not p and not q:
            return True
        
        if (p and not q) or (q and not p) or (q.val != p.val):
            return False
        
        if q.val == p.val:
            return self.sameSubtree(p.left, q.left) and self.sameSubtree(p.right, q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        
        if self.sameSubtree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        



        