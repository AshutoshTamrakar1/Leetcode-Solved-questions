# Problem: 1221. Split a String in Balanced Strings
# Link: https://leetcode.com/problems/split-a-string-in-balanced-strings/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/split-a-string-in-balanced-strings/submissions/864377492/

class Solution:
    def balancedStringSplit(self, s):
        check = {'R': 0, 'L': 0}
        count=0
        for word in s:
            check[word] += 1
            if check['R'] == check['L']:
                count += 1
                check['R'] = 0
                check['L'] = 0
        return count
