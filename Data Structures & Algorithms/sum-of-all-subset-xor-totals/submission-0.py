class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # nums = [1,4]
        # subset = [1]
        res = 0
        subset = [] 
        def dfs(i):
            nonlocal res
            if i > len(nums) - 1:
                if not subset:
                    return

                accXor = 0
                for n in subset:
                    accXor ^= n
                
                res += accXor
                return

            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res
        

            
        