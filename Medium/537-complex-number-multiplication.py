# Problem: 537. Complex Number Multiplication
# Link: https://leetcode.com/problems/complex-number-multiplication/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/complex-number-multiplication/submissions/863892659/

class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        n1 = num1.split("+")
        n2 = num2.split("+")
        a = (int(n1[0]),int((str(n1[1])).replace("i","")))
        b = (int(n2[0]),int((str(n2[1])).replace("i","")))

        real = a[0]*b[0] - a[1]*b[1]
        imag = a[0]*b[1] + a[1]*b[0]
        complex_number = str(real) + '+' + str(imag) + 'i'
        return complex_number
