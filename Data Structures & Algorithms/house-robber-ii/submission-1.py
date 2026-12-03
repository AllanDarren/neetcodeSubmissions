class Solution:
    def rob(self, nums: List[int]) -> int:
        #max(nums[i] + max(i + 2), max(i + 1))
        caches = [{}, {}]
        if len(nums) == 1:
            return nums[0]
            
        def dfs(start, i):
            if start == 0:
                if i >= len(nums) - 1:
                    return 0
            
            if start == 1:
                if i >= len(nums):
                    return 0
            
            if i in caches[start]:
                return caches[start][i]
            
            caches[start][i] = max(nums[i] + dfs(start, i + 2), dfs(start, i + 1))

            return caches[start][i]


        return max(dfs(0, 0), dfs(1, 1))

        