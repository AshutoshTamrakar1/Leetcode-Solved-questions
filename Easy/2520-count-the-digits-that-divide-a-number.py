# Problem: 2520. Count the Digits That Divide a Number
# Link: https://leetcode.com/problems/count-the-digits-that-divide-a-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/count-the-digits-that-divide-a-number/submissions/878134923/

class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        l = [str(d) for d in str(num)]
        for i in l:
            if num % int(i) == 0:
                count +=1
        return count
