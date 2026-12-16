# Problem: 11. Container With Most Water
# Link: https://leetcode.com/problems/container-with-most-water/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/container-with-most-water/submissions/1341675205/

class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_area = 0
        i = 0
        j = len(height)-1
        
        while i <= j:
            if height[i] > height[j]:
                max_area = max(max_area, height[j] * (j-i))
                j -= 1

            elif height[i] <= height[j]:
                max_area = max(max_area,height[i] * (j-i))
                i += 1
             
        return max_area
