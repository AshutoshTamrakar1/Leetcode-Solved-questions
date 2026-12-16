# Problem: 1207. Unique Number of Occurrences
# Link: https://leetcode.com/problems/unique-number-of-occurrences/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1354268249/

class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        freq ={}
        for num in arr:
            freq[num] = freq.get(num, 0) + 1
        seen_values = set()
        for value in freq.values():
            if value in seen_values:
                return False
            seen_values.add(value)
        return True
