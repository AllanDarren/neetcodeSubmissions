class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r ) // 2
            if nums[m] == target:
                return m
            if target > nums[m]:
                l = m + 1
            else:
                r = m - 1
        
        if nums[l] == target:
            return l
        else:
            return -1


        