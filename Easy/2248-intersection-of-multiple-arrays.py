# Problem: 2248. Intersection of Multiple Arrays
# Link: https://leetcode.com/problems/intersection-of-multiple-arrays/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/intersection-of-multiple-arrays/submissions/914795634/

class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
        freq  = {}
        l = len(nums)
        for num in nums:
            for n in set(num):
                freq[n] = freq.get(n,0) +1
        ans = []
        for n,count in freq.items():
            if count == l:
                ans.append(n)
                
        return sorted(ans)
