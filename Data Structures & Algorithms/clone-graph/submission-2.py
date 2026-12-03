"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
         if not node:
             return None

         oldToClone = {node: Node(node.val)}
         que = deque()
         que.append(node)

         while que:
            cur = que.popleft()
            for nb in cur.neighbors:
                if nb not in oldToClone:
                    que.append(nb)
                    clone = Node(nb.val)
                    oldToClone[nb] = clone

                oldToClone[cur].neighbors.append(oldToClone[nb])
            
         return oldToClone[node]

            

        
            
                







        