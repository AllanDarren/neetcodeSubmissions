# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findHeight(self, root):
        if not root:
            return 0
        
        return 1 + max(self.findHeight(root.left), self.findHeight(root.right))

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

         
        if self.findHeight(root.left) > self.findHeight(root.right) + 1 or self.findHeight(root.left) + 1 < self.findHeight(root.right):
            return False
        
        return self.isBalanced(root.left) and self.isBalanced(root.right)
        