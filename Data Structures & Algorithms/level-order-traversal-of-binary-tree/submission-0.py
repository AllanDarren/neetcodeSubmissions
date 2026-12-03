# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        visited = deque()
        visited.append(root)
        level = 0
        while len(visited) > 0:
            n = len(visited)
            lvlList = []
            for i in range(n):
                node = visited.popleft()
                if node:
                    lvlList.append(node.val)
                    visited.append(node.left)
                    visited.append(node.right)

            res.append(lvlList)
            
        res.pop()
        return res
        
        
            


            





        