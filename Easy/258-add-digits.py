# Problem: 258. Add Digits
# Link: https://leetcode.com/problems/add-digits/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/add-digits/submissions/885796814/

class Solution:
    def addDigits(self, num: int) -> int:
        while len(str(num)) > 1:
            result = 0
            for c in str(num):
                result += int(c)            
            num = result
        
        return num
