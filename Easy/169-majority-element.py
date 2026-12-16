# Problem: 169. Majority Element
# Link: https://leetcode.com/problems/majority-element/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/majority-element/submissions/912305570/

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        d = {}
        maj = None # initialize the majority element as None
        cnt = 0
        for num in nums:
            d[num] = d.get(num, 0) + 1 # increment the count of num in d
            if d[num] > cnt:
                maj = num
                cnt = d[num]
                if cnt > n / 2:
                    break
        return maj
