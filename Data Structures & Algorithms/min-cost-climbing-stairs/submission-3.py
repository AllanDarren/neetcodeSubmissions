class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        mem = {}
        def dfs(step):
            if step >= len(cost):
                return 0
            
            if step in mem:
                return mem[step]
            
            mem[step] = cost[step] + min(dfs(step + 1), dfs(step + 2))

            return mem[step]
        
        return min(dfs(0), dfs(1))



        