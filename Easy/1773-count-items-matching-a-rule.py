# Problem: 1773. Count Items Matching a Rule
# Link: https://leetcode.com/problems/count-items-matching-a-rule/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/count-items-matching-a-rule/submissions/863332386/

class Solution:
    def countMatches(self, items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
        if ruleKey =="type":
            k=0
        elif ruleKey == "color":
            k=1
        elif ruleKey == "name":
            k=2

        count = 0
        for i in range(len(items)):
            if ruleValue == items[i][k]:
                count += 1
        
        return count
