# Problem: 347. Top K Frequent Elements
# Link: https://leetcode.com/problems/top-k-frequent-elements/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/top-k-frequent-elements/submissions/2021062865

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []
        for num in nums:
            freq[num] = freq.get(num,0) + 1

        sorted_items = sorted(freq.items(), key = lambda item: item[1], reverse = True)
        return [num for num, count in sorted_items[:k]]
