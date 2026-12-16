# Problem: 2678. Number of Senior Citizens
# Link: https://leetcode.com/problems/number-of-senior-citizens/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1360478509/

class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count = 0
        for i in range(len(details)):
            if (int(details[i][11]) * 10) + int(details[i][12]) > 60:
                count += 1

        return count
