class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        i = 0

        while i < len(nums):
            curr = 0
            while i < len(nums) and nums[i] == 1:
                curr += 1
                i += 1
            
            res = max(res, curr)
            curr = 0
            i += 1
        return res
        