# Problem: 735. Asteroid Collision
# Link: https://leetcode.com/problems/asteroid-collision/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1356820715/

class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for i in range(len(asteroids)):
            while stack and stack[-1] > 0 and asteroids[i] < 0:
                if abs(stack[-1]) == abs(asteroids[i]):
                    stack.pop()
                    break
                elif abs(stack[-1]) < abs(asteroids[i]):
                    stack.pop()
                else:
                    break
            else:
                stack.append(asteroids[i])

        return stack
