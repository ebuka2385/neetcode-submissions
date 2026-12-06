class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # left should be less than right
        # if left greater than right update left to curr pos of left and update right
        # if right is greater than left
        # update max profit
        # then move right pointer

        l = 0
        r = l + 1
        maxProfit = 0
   
        while r < len(prices):
            if prices[l] > prices[r]:
                l = r
            else:
                profit = abs(prices[r] - prices[l])
                maxProfit = max(maxProfit, profit)
            r += 1
        return maxProfit
