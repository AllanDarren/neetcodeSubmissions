class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minimum = prices[0]
        i = 0

        while i <= len(prices) - 1:
            if prices[i] - minimum > 0:
                profit = max(profit, prices[i] - minimum)

            minimum = min(minimum, prices[i])
            i += 1
            
        
        return profit


        