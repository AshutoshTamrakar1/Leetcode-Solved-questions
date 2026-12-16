# Problem: 728. Self Dividing Numbers
# Link: https://leetcode.com/problems/self-dividing-numbers/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/self-dividing-numbers/submissions/903053404/

class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        def is_self_dividing(n):
            s = str(n)
            for d in s:
                d = int(d)
                if d == 0 or n % d != 0:
                    return False
            return True
    
        l = []
        for n in range(left, right + 1):
            if is_self_dividing(n):
                l.append(n)
        return l
