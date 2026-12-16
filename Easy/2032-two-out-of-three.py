# Problem: 2032. Two Out of Three
# Link: https://leetcode.com/problems/two-out-of-three/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/two-out-of-three/submissions/913067830/

class Solution:
    def twoOutOfThree(self, nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
        s1 = set(nums1)
        s2 = set(nums2)
        s3 = set(nums3)

        freq = {}

        for num in s1:
            freq[num] = freq.get(num, 0) + 1
        for num in s2:
            freq[num] = freq.get(num, 0) + 1
        for num in s3:
            freq[num] = freq.get(num, 0) + 1
        
        l= []
        for num,count in freq.items():
            if count >= 2:
                l.append(num)
        
        return l
