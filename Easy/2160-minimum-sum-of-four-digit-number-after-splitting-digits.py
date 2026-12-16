# Problem: 2160. Minimum Sum of Four Digit Number After Splitting Digits
# Link: https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/submissions/895503786/

class Solution:
    def minimumSum(self, num: int) -> int:
        l =[]
        for n in str(num):
            l.append(int(n))

        l = sorted(l)
        new1 = l[0]*10 + l[-1]
        new2= l[1]*10 + l[-2]
        return new1+new2
