# Problem: 1475. Final Prices With a Special Discount in a Shop
# Link: https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/submissions/926087139/

class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        stack = []
        for i in range(len(prices)):
            while stack and prices[stack[-1]] >= prices[i]:
                j = stack.pop()
                prices[j] -= prices[i]
            stack.append(i)
        return prices
