class Solution:
    def climbStairs(self, n: int) -> int:
        cache = defaultdict(int)
        def dfs(step):
            if step == n:
                return 1
            
            if step in cache:
                return cache[step]
            
            if step > n:
                return 0
            
            cache[step] = dfs(step + 1) + dfs(step + 2)
            return cache[step]
            
        return dfs(0)