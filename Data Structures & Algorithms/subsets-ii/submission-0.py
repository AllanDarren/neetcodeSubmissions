class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        visited = set()
        res = []
        subset = []

        def backtrack(i):
            if i == len(nums):
                copiedSubset = subset.copy()
                copiedSubset.sort()
                copiedSubset = tuple(copiedSubset)
                if copiedSubset not in visited:
                    res.append(subset.copy())
                    visited.add(tuple(copiedSubset))
                    return 
                return
            
            subset.append(nums[i])
            backtrack(i + 1)
            subset.pop()
            backtrack(i + 1)
        backtrack(0)
        print(visited)
        return res

        