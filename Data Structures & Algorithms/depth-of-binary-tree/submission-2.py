# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        visited = []
        visited.append((root, 1))
        depth = 0

        while len(visited) > 0:
            node = visited.pop()
            if node[0]:
                visited.append((node[0].right, node[1] + 1))
                visited.append((node[0].left, node[1] + 1))
            
            depth = max(depth, node[1])

        return depth - 1
            

            


        