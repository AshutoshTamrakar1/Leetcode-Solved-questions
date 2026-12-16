# Problem: 1497. Check If Array Pairs Are Divisible by k
# Link: https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/submissions/921686862/

class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        count = [0] * k
        for a in arr:
            count[a % k] += 1
        for i in range(1, k//2+1):
            if count[i] != count[k-i]:
                return False
        return count[0] % 2 == 0
