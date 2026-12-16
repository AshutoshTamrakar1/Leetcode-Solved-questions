# Problem: 1539. Kth Missing Positive Number
# Link: https://leetcode.com/problems/kth-missing-positive-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/kth-missing-positive-number/submissions/916723697/

class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        missing_count = 0
        j = 0
        for i in range(1,max(arr)+k+1):
            if j < len(arr) and i == arr[j]:
                j += 1
            else:
                missing_count += 1
                if missing_count == k:
                    return i
