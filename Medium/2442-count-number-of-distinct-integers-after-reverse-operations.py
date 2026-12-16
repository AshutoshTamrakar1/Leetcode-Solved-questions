# Problem: 2442. Count Number of Distinct Integers After Reverse Operations
# Link: https://leetcode.com/problems/count-number-of-distinct-integers-after-reverse-operations/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/count-number-of-distinct-integers-after-reverse-operations/submissions/912665591/

class Solution:
    def countDistinctIntegers(self, nums: List[int]) -> int:
        s = set()
        for x in nums:
            s.add(x)
            s.add(int(str(x)[::-1]))
        return len(s)
