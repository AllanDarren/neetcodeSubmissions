class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        profit = 0

        while r <= len(prices) - 1:
            if prices[r] < prices[l]:
                l = r
            
            else:
                newProfit = prices[r] - prices[l]
                profit = max(newProfit, profit)

            r += 1

        return profit

        