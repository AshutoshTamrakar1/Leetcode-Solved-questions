# Problem: 434. Number of Segments in a String
# Link: https://leetcode.com/problems/number-of-segments-in-a-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-segments-in-a-string/submissions/875568620/

class Solution:
    def countSegments(self, s: str) -> int:
        l = s.split()
        return len(l)
