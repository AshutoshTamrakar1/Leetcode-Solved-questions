# Problem: 1347. Minimum Number of Steps to Make Two Strings Anagram
# Link: https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/submissions/915471758/

class Solution:
    def minSteps(self, s: str, t: str) -> int:
        s_count = {}
        t_count = {}
        
        for char in s:
            if char in s_count:
                s_count[char] += 1
            else:
                s_count[char] = 1
                
        for char in t:
            if char in t_count:
                t_count[char] += 1
            else:
                t_count[char] = 1
                
        matches = 0
        for key in s_count.keys():
            if key in t_count:
                matches += min(s_count[key], t_count[key])
                
        return len(s) - matches
