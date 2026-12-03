class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def backtrack(i):
            if i == len(nums) - 1:
                return [[nums[i]]]

            perm = backtrack(i + 1)
            res = []
            for s in perm:
                for j in range(len(s) + 1):
                    sCopy = s.copy()
                    sCopy.insert(j, nums[i])
                    res.append(sCopy)
            return res  
        
        return backtrack(0)

