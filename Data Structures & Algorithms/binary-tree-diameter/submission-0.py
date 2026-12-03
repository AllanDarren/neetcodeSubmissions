# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    diameter = 0
    def maxLength(self, root):
        if not root:
            return 0
        
        return max(self.maxLength(root.left) + 1, self.maxLength(root.right) + 1)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return
            
        self.diameter = max(self.diameter, self.maxLength(root.left) + self.maxLength(root.right))

        self.diameterOfBinaryTree(root.left)
        self.diameterOfBinaryTree(root.right)

        return self.diameter


        