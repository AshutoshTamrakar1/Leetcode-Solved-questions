# Problem: 680. Valid Palindrome II
# Link: https://leetcode.com/problems/valid-palindrome-ii/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/valid-palindrome-ii/submissions/2022894161

class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        def is_palindrome(left,right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        while left < right :
            if s[left] != s[right]:
                return is_palindrome(left + 1,right) or is_palindrome(left, right - 1)
            left += 1
            right -= 1
        return True
