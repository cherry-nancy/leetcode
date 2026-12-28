class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices or len(prices) < 2:
            return 0
        
        max_profit = 0
        min_price = prices[0]
        
        for price in prices:
            min_price = min(min_price, price)
            potential_profit = price - min_price
            max_profit = max(max_profit, potential_profit)
            
        return max_profit

# one-pass greedy algorithm
#TC： O（n), SC: O(1)
# A greedy algorithm with a running minimum. At each iteration, you only need to answer three questions:
# 1. what is the lowest price I have seen so far?
# 2. How much profit would I make if I sold today?
# 3. Is this profit better than my previous best?

