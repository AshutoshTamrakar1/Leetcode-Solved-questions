# Problem: 1814. Count Nice Pairs in an Array
# Link: https://leetcode.com/problems/count-nice-pairs-in-an-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/count-nice-pairs-in-an-array/submissions/923500795/

class Solution:
    def countNicePairs(self, nums: List[int]) -> int:
        def rev(n):
            r = 0
            while n > 0:
                r = r * 10 + n % 10
                n = n // 10
            return r
        count = 0
        freq = {}
        for num in nums:
            diff = num - rev(num)
            if diff in freq:
                count += freq[diff]
                freq[diff] += 1
            else:
                freq[diff] = 1

        return count % (10**9 + 7)
