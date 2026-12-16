# Problem: 2295. Replace Elements in an Array
# Link: https://leetcode.com/problems/replace-elements-in-an-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/replace-elements-in-an-array/submissions/919977334/

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        index_map = {num: i for i, num in enumerate(nums)}
        for op in operations:
            if op[0] in index_map:
                x = index_map[op[0]]
                nums[x] = op[1]
                index_map[op[1]] = x
                del index_map[op[0]]
        return nums
