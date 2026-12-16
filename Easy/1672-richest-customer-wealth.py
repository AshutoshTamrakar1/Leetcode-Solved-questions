# Problem: 1672. Richest Customer Wealth
# Link: https://leetcode.com/problems/richest-customer-wealth/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/richest-customer-wealth/submissions/898757547/

class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        l=[]
        for i in range(len(accounts)):
            l.append(sum(accounts[i]))
        return max(l)
