class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        for i in range(1,len(prices)):
            if prices[i]-prices[i-1]>0:
                profit+=prices[i]-prices[i-1]
        return profit
    

    # The key idea is that capturing every positive price difference is equivalent to buying 
    # at every valley and selling at every peak.
    # Time complexity o(n)
    # SC: O(1)