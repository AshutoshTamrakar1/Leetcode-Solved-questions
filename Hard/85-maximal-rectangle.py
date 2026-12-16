# Problem: 85. Maximal Rectangle
# Link: https://leetcode.com/problems/maximal-rectangle/
# Difficulty: Hard
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1374566424/

class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        v = []
        mah = 0
        max_area = 0

        def largestRectangleArea(heights: List[int]) -> int:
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

        for j in range(m):
            v.append(int(matrix[0][j]))

        max_area = largestRectangleArea(v)


        for i in range(1,n):
            for j in range(m):
                if int(matrix[i][j]) == 0:
                    v[j] = 0
                else:
                    v[j] = v[j] + int(matrix[i][j])

            max_area = max(max_area,largestRectangleArea(v))
        return max_area
