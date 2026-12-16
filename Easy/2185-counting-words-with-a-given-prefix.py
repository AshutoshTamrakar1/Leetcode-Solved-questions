# Problem: 2185. Counting Words With a Given Prefix
# Link: https://leetcode.com/problems/counting-words-with-a-given-prefix/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/counting-words-with-a-given-prefix/submissions/870621871/

class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        k = len(pref)
        count = 0
        for i in range(len(words)):
            if pref == words[i][:k]:
                count += 1
        return count
