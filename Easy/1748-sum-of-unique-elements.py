# Problem: 1748. Sum of Unique Elements
# Link: https://leetcode.com/problems/sum-of-unique-elements/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sum-of-unique-elements/submissions/911097357/

class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        # create an empty dictionary to store the frequency of each element
        freq = {}
        # iterate over the array and update the frequency of each element
        for num in nums:
            # if the element is already in the dictionary, increment its frequency by one
            if num in freq:
                freq[num] += 1
            # otherwise, initialize its frequency to one
            else:
                freq[num] = 1
        # create a variable to store the sum of unique elements
        ans = 0
        # iterate over the dictionary and add only those elements that have a frequency of one to the sum
        for key, value in freq.items():
            if value == 1:
                ans += key

        return ans
