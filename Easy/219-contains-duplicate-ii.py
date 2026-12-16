# Problem: 219. Contains Duplicate II
# Link: https://leetcode.com/problems/contains-duplicate-ii/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/contains-duplicate-ii/submissions/2021044549

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        last_seen = {}
        distance = 0
        for i,num in enumerate(nums):
            if num in last_seen:
                distance  = i - last_seen[num]
                if abs(distance) <= k:
                    return True
            last_seen[num] = i
        return False
