# Problem: 692. Top K Frequent Words
# Link: https://leetcode.com/problems/top-k-frequent-words/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/top-k-frequent-words/submissions/2021084620

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = {}
        for word in words:
            freq[word] = freq.get(word,0) + 1

        sorted_items = sorted(freq.items(), key = lambda item : (-item[1], item[0]))

        return [word for word, count in sorted_items[:k]]
