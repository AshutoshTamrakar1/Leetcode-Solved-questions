# Problem: 2582. Pass the Pillow
# Link: https://leetcode.com/problems/pass-the-pillow/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/pass-the-pillow/submissions/1319444957/

class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        full_rounds = time // (n - 1)
        extra_time = time % (n - 1)
        if full_rounds % 2 == 0:
            return extra_time + 1  
        else:
            return n - extra_time
