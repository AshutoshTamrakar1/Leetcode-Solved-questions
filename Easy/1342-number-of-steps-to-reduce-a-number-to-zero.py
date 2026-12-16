# Problem: 1342. Number of Steps to Reduce a Number to Zero
# Link: https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/submissions/885802038/

class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0
        while num !=0:
            if num %2 == 0:
                num = num/2
                count += 1
            else:
                num = num -1
                count += 1
        return count
