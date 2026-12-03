class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        res = []
        subset = []

        def dfs(i):
            if len(subset) > k:
                return

            if i > n:
                if len(subset) != k:
                    return
                res.append(subset.copy())
                return
                
            subset.append(i)
            dfs(i + 1)
            subset.pop()
            dfs(i + 1)
        
        dfs(1)
        return res
        