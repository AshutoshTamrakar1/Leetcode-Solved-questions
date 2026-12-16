# Problem: 771. Jewels and Stones
# Link: https://leetcode.com/problems/jewels-and-stones/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/jewels-and-stones/submissions/910379077/

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        stone_freq = {}
        for stone in stones:
            if stone in stone_freq:
                stone_freq[stone] += 1
            else:
                stone_freq[stone] = 1
        
        count_jewels = 0
        for jewel in jewels:
            if jewel in stone_freq:
                count_jewels += stone_freq[jewel]
        return count_jewels
