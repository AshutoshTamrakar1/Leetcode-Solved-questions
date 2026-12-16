# Problem: 451. Sort Characters By Frequency
# Link: https://leetcode.com/problems/sort-characters-by-frequency/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/sort-characters-by-frequency/submissions/914181480/

class Solution:
    def frequencySort(self, s: str) -> str:
        chars = list(s)
        freq = {}
        for char in chars:
            freq[char] = freq.get(char,0) +1
        result = sorted(chars, key=lambda x: (-freq[x], ord(x)))
        return ''.join(result)
