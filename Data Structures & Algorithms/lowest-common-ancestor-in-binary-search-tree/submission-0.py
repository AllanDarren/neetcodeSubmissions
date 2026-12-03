# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isAncestor(self, root: TreeNode, p: TreeNode):
        if not root:
            return False
        
        if root.val == p.val:
            return True
        
        return self.isAncestor(root.right, p) or self.isAncestor(root.left, p)

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # a node is common ancestor of two nodes if I can reach both of them from this node

        #every level I save the common ancestor and this ancestor is going to be the lowest one

        # Don't forget to compare the actual node value because he can be be his own ancestor

        #code implementation;
        if root.val == p.val or root.val == q.val:
            return root
        
        if (p.val > root.val  and q.val < root.val ):
            return root
        
        if (p.val < root.val and q.val > root.val):
            return root
        
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        
        return self.lowestCommonAncestor(root.right, p, q)

        
        
        
        
        