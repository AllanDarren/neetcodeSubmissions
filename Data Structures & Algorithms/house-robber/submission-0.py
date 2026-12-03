class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in cache:
                robbed = cache[i]
            
            else:
                cache[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))
                robbed = cache[i]
            
            return robbed
        
        return(dfs(0))