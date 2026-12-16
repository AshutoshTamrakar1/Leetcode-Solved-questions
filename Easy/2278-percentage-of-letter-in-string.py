# Problem: 2278. Percentage of Letter in String
# Link: https://leetcode.com/problems/percentage-of-letter-in-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/percentage-of-letter-in-string/submissions/868657523/

class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        a = list(s)
        count = 0
        for i in range(0, len(a)):
            if (letter == a[i]):
                count = count + 1
        return (count*100//len(a))
