# Problem: 1832. Check if the Sentence Is Pangram
# Link: https://leetcode.com/problems/check-if-the-sentence-is-pangram/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-the-sentence-is-pangram/submissions/863843783/

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        if len(set(sentence)) == 26:
            return True
        else:
            return False
