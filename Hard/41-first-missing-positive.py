# Problem: 41. First Missing Positive
# Link: https://leetcode.com/problems/first-missing-positive/
# Difficulty: Hard
# Language: Python3
# Submission: https://leetcode.com/problems/first-missing-positive/submissions/921142908/

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        hash_map = {}

        # Step 1: Add all positive numbers to the hash map
        for i in range(n):
            if nums[i] > 0:
                hash_map[nums[i]] = True

        # Step 2: Find the first missing positive number
        for i in range(1, n+1):
            if i not in hash_map:
                return i

        # Step 3: If all numbers are present, return n+1
        return n + 1
