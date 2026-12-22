class Solution:
    def rob(self, nums: List[int]) -> int:
        # [1, 2, 1, 9, 10, 4, 5] O(n)
        mem = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in mem:
                return mem[i]
            
            mem[i] = nums[i] + max(dfs(i + 2), dfs(i + 3))

            return mem[i]

        return max(dfs(0), dfs(1))