class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        mem1 = {}
        mem2 = {}
        nums1 = nums[:-1].copy()
        nums2 = nums[1:].copy()

        def dfs(i, arr, mem):
            if i >= len(arr):
                return 0
            
            if i in mem:
                return mem[i]

            mem[i] = max(arr[i] + dfs(i + 2, arr, mem), dfs(i + 1, arr, mem))
            print(mem[i])
            return mem[i]
        
        return max(dfs(0, nums1, mem1), dfs(0, nums2, mem2))