# Problem: 1662. Check If Two String Arrays are Equivalent
# Link: https://leetcode.com/problems/check-if-two-string-arrays-are-equivalent/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-two-string-arrays-are-equivalent/submissions/867625898/

class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        total1 = ''
        total2 = ''
        for ele in range(0, len(word1)):
            total1 = total1 + word1[ele]

        for ele in range(0, len(word2)):
            total2 = total2 + word2[ele]

        if total1 == total2 :
            return True
        else:
            return False
