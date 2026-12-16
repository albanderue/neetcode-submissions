class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        profit = [0]
        i = 1
        while i < len(prices):
            if prices[i] < buy:
                buy = prices[i]
                i += 1
            elif prices[i] - buy > 0:
                maxi, index = prices[i], i
                for k in range(i, len(prices)):
                    if prices[k] > maxi:
                        maxi, index = prices[k], k
                profit.append(maxi - buy)
                buy = maxi
                i = index
            else:
                i += 1
        return max(profit)
                

