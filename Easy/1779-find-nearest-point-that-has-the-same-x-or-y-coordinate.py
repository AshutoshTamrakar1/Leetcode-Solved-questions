# Problem: 1779. Find Nearest Point That Has the Same X or Y Coordinate
# Link: https://leetcode.com/problems/find-nearest-point-that-has-the-same-x-or-y-coordinate/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-nearest-point-that-has-the-same-x-or-y-coordinate/submissions/859103731/

class Solution:
    def nearestValidPoint(self, x: int, y: int, points: List[List[int]]) -> int:
        init_d=float('inf')
        ans=-1
        for i in range(len(points)):
            a, b = points[i]
            if a==x or b==y:
                d = abs(a-x) + abs(b-y)
                if d < init_d:
                    init_d, ans = d, i
        return ans
