# Problem: 66. Plus One
# Link: https://leetcode.com/problems/plus-one/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/plus-one/submissions/880072566/

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        l =int("".join(map(str, digits))) +1
        return list(map(int, str(l)))
