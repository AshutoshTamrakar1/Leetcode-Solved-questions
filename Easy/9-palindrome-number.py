# Problem: 9. Palindrome Number
# Link: https://leetcode.com/problems/palindrome-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/palindrome-number/submissions/903029692/

class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x) == str(x)[::-1]
