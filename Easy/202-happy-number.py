# Problem: 202. Happy Number
# Link: https://leetcode.com/problems/happy-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/happy-number/submissions/859832412/

class Solution:
    def isHappy(self, n: int) -> bool:
       s = set()
       while n != 1:
           if n in s: return False
           s.add(n)
           n = sum([int(i) ** 2 for i in str(n)])
       else:
            return True
