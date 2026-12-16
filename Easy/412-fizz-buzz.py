# Problem: 412. Fizz Buzz
# Link: https://leetcode.com/problems/fizz-buzz/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/fizz-buzz/submissions/869862500/

class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        l = [i for i in range(1,n+1)]
        answer = []
        for i in l:
            if i % 5 == 0 and i % 3 == 0 :
                answer.append("FizzBuzz")
            elif i % 3 == 0:
                answer.append("Fizz")
            elif i % 5 == 0:
                answer.append("Buzz")
            else:
                answer.append(str(i))
        return answer
