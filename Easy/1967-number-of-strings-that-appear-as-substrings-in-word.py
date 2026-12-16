# Problem: 1967. Number of Strings That Appear as Substrings in Word
# Link: https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/submissions/866460554/

class Solution:
    def numOfStrings(self, patterns: List[str], word: str) -> int:
        count = 0
        for item in patterns:
            if item in word:
                count += 1
        return count
