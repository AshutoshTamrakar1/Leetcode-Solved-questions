# Problem: 1679. Max Number of K-Sum Pairs
# Link: https://leetcode.com/problems/max-number-of-k-sum-pairs/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/max-number-of-k-sum-pairs/submissions/1346466161/

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        L = 0
        R = len(nums)-1
        ans = 0

        nums = sorted(nums)

        while L < R :
            if nums[L] + nums[R] < k:
                L += 1
            elif nums[L] + nums[R] > k:
                R -= 1
            else:
                L+= 1
                R-= 1
                ans += 1
        return ans
