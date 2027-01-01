class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #[1, 2, 3, -1, 0]
        
        res = max(nums)
        curMin, curMax = 1, 1

        for n in nums:
            # handle le 0
            if n == 0:
                curMin, curMax = 1, 1
            
            tempMax = curMax * n
            curMax = max(curMax * n, n, curMin * n)
            curMin = min(curMin * n, n, tempMax)
            res = max(res, curMax, curMin)
        
        return max(res, curMax, curMin)



        