# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        que = deque()
        bfs = [(root, 0)]
        que.append((root, 0))

        
        while que:
            cur = que.popleft()
            if cur[0]:
                if cur[0].left:
                    que.append((cur[0].left, cur[1]+ + 1))
                    bfs.append((cur[0].left, cur[1] + 1))
                if cur[0].right:
                    que.append((cur[0].right, cur[1] + 1))
                    bfs.append((cur[0].right, cur[1] + 1))
        if not cur[0]:
            return []
                
        res = [[] for _ in range(cur[1] + 1)]

        for node in bfs:
            res[node[1]].append(node[0].val)
        
        return res
                