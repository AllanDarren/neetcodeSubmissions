class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = []
        prefix = 1
        suffix = 1
        
        for n in nums:
            res.append(prefix)
            prefix *= n

        for i in range(len(nums) - 1, 0, -1):
            res[i] *= suffix
            suffix *= nums[i]

        res[0] *= suffix

        return res


        