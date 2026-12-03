class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subSet = []
        # [4, 2, 1] targe = 3
        # subSet = [2]
        def dfs(i, total):
            if i >= len(nums):
                return

            if total > target:
                return

            if total == target:
                res.append(subSet.copy())
                return

            subSet.append(nums[i])
            dfs(i, total + nums[i])

            subSet.pop()
            dfs(i + 1, total)

        dfs(0, 0)
        return res

            
