# Problem: 387. First Unique Character in a String
# Link: https://leetcode.com/problems/first-unique-character-in-a-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1393179433/

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}
        q = deque()
        for char in s:
            count[char] = count.get(char, 0) + 1
            q.append(char)

        for char in q:
            if char in count and count[char] == 1:
                return s.find(char)
        return -1
