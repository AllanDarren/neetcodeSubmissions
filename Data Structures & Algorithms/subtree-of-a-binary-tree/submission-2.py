# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #taste cases :
            #two None trees -> True
            #same trees -> True
            #subroot Tree is bigger -> False
            #classic case subroot Tree is smaller -> True or False
            # one node subroot in the Tree -> True if not in Tree -> False        
        def sameTree(p, q):
            if not p and not q:
                return True
            
            if p and not q or q and not p or p.val != q.val:
                return False
            
            return sameTree(p.left, q.left) and sameTree(p.right, q.right)
        if not root:
            return False
        
        if sameTree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)




        