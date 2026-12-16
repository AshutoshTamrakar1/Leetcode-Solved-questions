# Problem: 56. Merge Intervals
# Link: https://leetcode.com/problems/merge-intervals/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/merge-intervals/submissions/2163999413/

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        results= []
        curr = intervals[0]

        for next_interval in intervals[1:]:
            if next_interval[0] <= curr[1] :
                curr[1] = max(curr[1],next_interval[1])
            else:
                results.append(curr)
                curr = next_interval
        results.append(curr)

        return results
