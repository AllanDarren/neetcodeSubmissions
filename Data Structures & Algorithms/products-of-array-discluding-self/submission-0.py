class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixe = [1] * (len(nums) + 1)
        suffixe = [1] * (len(nums) + 1)
        res = [1] * len(nums)
        for i in range(len(nums)):
            prefixe[i] = nums[i] * prefixe[i - 1]
        
        for j in range(len(nums) - 1, 0, -1):
            suffixe[j] = suffixe[j + 1] * nums[j]
        
        for i in range(len(nums)):
            res[i] = prefixe[i - 1] * suffixe[i + 1]
        
        print(prefixe)
        print(suffixe)
        return res