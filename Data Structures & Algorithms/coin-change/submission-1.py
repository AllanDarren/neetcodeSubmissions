class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        mem = {}

        def dfs(i, curr):
            if i > len(coins) - 1:
                return float("inf")

            if curr > amount:
                return float("inf")

            if (i, curr) in mem:
               return mem[(i, curr)]

            if curr == amount:
                return 0
            
            mem[(i, curr)] = min(1 + dfs(i, curr + coins[i]), dfs(i + 1, curr))
            return mem[(i, curr)]

        res = dfs(0, 0)

        if res == float("inf"):
            return -1
        else :
            return res