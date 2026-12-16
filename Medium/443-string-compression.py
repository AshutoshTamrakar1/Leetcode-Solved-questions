# Problem: 443. String Compression
# Link: https://leetcode.com/problems/string-compression/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/string-compression/submissions/1341080133/

class Solution:
    def compress(self, chars: List[str]) -> int:
        n = len(chars)
        index = 0
        count = 1

        for i in range(1, n):
            if chars[i] == chars[i - 1]:
                count += 1
            else:
                chars[index] = chars[i - 1]
                index += 1
                if count > 1:
                    for c in str(count):
                        chars[index] = c
                        index += 1
                count = 1

        chars[index] = chars[n - 1]
        index += 1
        if count > 1:
            for c in str(count):
                chars[index] = c
                index += 1

        return index
