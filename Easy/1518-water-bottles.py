# Problem: 1518. Water Bottles
# Link: https://leetcode.com/problems/water-bottles/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/water-bottles/submissions/1320620357?envType=daily-question&envId=2024-07-07

class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        drink = 0
        while numBottles >= numExchange:
            drink += numExchange
            numBottles -= numExchange

            numBottles += 1
        return drink + numBottles
