class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i, j = 0, 0
        value = 0
        temp = 0
        res = float('inf')
        while j < len(nums):
            value += nums[j]
            temp += 1
            j += 1
            while i < j and value - nums[i] >= target:
                value -= nums[i]
                temp -= 1
                i += 1
            
            if value >= target: 
                res = min(temp, res)

            

        return res if res != float('inf') else 0
            


