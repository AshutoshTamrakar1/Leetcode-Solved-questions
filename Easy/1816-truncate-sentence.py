# Problem: 1816. Truncate Sentence
# Link: https://leetcode.com/problems/truncate-sentence/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/truncate-sentence/submissions/869885668/

class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        return ' '.join(s.split()[:k])
