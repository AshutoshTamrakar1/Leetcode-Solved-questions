# Problem: 303. Range Sum Query - Immutable
# Link: https://leetcode.com/problems/range-sum-query-immutable/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/range-sum-query-immutable/submissions/902424319/

class NumArray:

    def __init__(self, nums: List[int]):
        self.lst = []
        sum_ = 0
        for i in nums:
            sum_ += i
            self.lst.append(sum_)


    def sumRange(self, i: int, j: int) -> int:
        if i > 0 and j >0:
            return self.lst[j] - self.lst[i-1]
        else:
            return self.lst[j]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
