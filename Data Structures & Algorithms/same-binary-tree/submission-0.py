# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        pVisited = []
        qVisited = []
        pVisited.append(p)
        qVisited.append(q)

        while len(pVisited) > 0 and len(qVisited) > 0:
            pNode = pVisited.pop()
            qNode = qVisited.pop()
            if qNode and pNode:
                if qNode.val != pNode.val:
                    return False
            elif qNode and not pNode:
                return False
            elif pNode and not qNode:
                return False 
            
            if qNode and pNode:
                pVisited.append(pNode.right)
                pVisited.append(pNode.left)
                qVisited.append(qNode.right)
                qVisited.append(qNode.left)
        
        return True
            
        