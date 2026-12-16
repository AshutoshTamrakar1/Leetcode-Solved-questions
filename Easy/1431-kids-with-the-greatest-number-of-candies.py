# Problem: 1431. Kids With the Greatest Number of Candies
# Link: https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/submissions/879309579/

class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        l = []
        for i in range(len(candies)):
            if candies[i] + extraCandies >= max(candies):
                l.append(True)
            else:
                l.append(False)

        return l
