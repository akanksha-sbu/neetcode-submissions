class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy, sell = prices[0], prices[0]

        for price in prices:
            if price < buy:
                buy = price
            profit = max(profit, price - buy)

        return profit