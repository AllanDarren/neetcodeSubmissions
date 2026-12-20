class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        memory = {}
        def dfs(step):
            if step in memory:
                return memory[step]

            if step >= len(cost):
                return 0
            
            memory[step] = cost[step] + min(dfs(step + 1), dfs(step + 2))
            return memory[step]

        return min(dfs(0), dfs(1))

        