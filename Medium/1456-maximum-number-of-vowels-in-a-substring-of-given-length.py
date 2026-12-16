# Problem: 1456. Maximum Number of Vowels in a Substring of Given Length
# Link: https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/submissions/1348775488/

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiouAEIOU"
        max_ = 0
        n = len(s)
        count = 0

        for i in range(k):
            if s[i] in vowels:
                count += 1

        max_ = count

        for i in range(k,n):
            if s[i-k] in vowels:
                count -=1


            if s[i] in vowels:
                count +=1

            max_ = max(max_,count)

        return max_
