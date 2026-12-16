# Problem: 1781. Sum of Beauty of All Substrings
# Link: https://leetcode.com/problems/sum-of-beauty-of-all-substrings/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/sum-of-beauty-of-all-substrings/submissions/919957464/

class Solution:
    def beautySum(self, s: str) -> int:
        length = len(s)
        substrs = [s[i: j] for i in range(length) for j in range(i + 1, length + 1)]
        beauty = []
        for i in substrs:
            if len(i)>2:
                se = set(i)
                l =[]
                for char in se:
                    l.append(i.count(char))
                beauty.append(max(l)-min(l))
        return sum(beauty)
