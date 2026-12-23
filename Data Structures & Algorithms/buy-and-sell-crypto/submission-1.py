class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prof = 0
        i = 0
        j = 1
        while j <= len(prices) - 1:
            diff = prices[j] - prices[i]
            if diff < 0:
                i = j
                continue
            prof = max(prof, diff)
            j += 1
        return prof 