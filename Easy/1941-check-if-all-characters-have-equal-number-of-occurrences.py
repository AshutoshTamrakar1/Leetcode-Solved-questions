# Problem: 1941. Check if All Characters Have Equal Number of Occurrences
# Link: https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/submissions/911094016/

class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        freq = {}
        for c in s: 
            if c in freq:
                freq[c] += 1
            else:
                freq[c] = 1 
        values = list(freq.values())
        return len(set(values)) == 1
