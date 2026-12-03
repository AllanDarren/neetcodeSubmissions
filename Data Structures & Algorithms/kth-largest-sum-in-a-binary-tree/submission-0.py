# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        queue = deque([root])
        while queue:
            lvlSum = 0
            for i in range(len(queue)):
                cur = queue.popleft()
                lvlSum += cur.val
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
            res.append(lvlSum)

        res.sort(reverse=True)
        print(res)
        return res[k - 1] if k <= len(res) else -1
            
                
        