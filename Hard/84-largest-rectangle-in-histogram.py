# Problem: 84. Largest Rectangle in Histogram
# Link: https://leetcode.com/problems/largest-rectangle-in-histogram/
# Difficulty: Hard
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1373200322/

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        index = 0

        while index < len(heights):
            if not stack or heights[index] >= heights[stack[-1]]:
                stack.append(index)
                index += 1
            else:
                top = stack.pop()
                area = heights[top] * (index if not stack else index - stack[-1] - 1)
                max_area = max(max_area, area)


        while stack:
            top = stack.pop()
            area = heights[top] * (index if not stack else index - stack[-1] - 1)
            max_area = max(max_area, area)

        return max_area
