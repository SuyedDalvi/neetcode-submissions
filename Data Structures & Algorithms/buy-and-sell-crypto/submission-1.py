"""
Not knowing this is a Dynamic Programming Pattern :P

Every day i will think of selling at the current price and calculate the profit on the basis of the least buy price i have so far.

"""

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit=0
        buyPrice=prices[0]
        for price in prices:
            buyPrice = min(buyPrice, price) # tracking the least price to buy
            profit = price - buyPrice # calculate the profit by selling on the given day
            maxProfit = max(maxProfit, profit) # if the profit is max, save it.
        
        return maxProfit
        