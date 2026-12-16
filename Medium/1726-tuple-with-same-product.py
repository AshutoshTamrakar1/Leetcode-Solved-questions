# Problem: 1726. Tuple with Same Product
# Link: https://leetcode.com/problems/tuple-with-same-product/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/tuple-with-same-product/submissions/917331881/

class Solution:
    def tupleSameProduct(self, nums: List[int]) -> int:
        prod_dict = {}
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                prod = nums[i] * nums[j]
                if prod not in prod_dict:
                    prod_dict[prod] = 0
                prod_dict[prod] += 1
        
        # Count valid tuples
        count = 0
        for key, value in prod_dict.items():
            if value > 1:
                count += value * (value - 1) // 2
        
        return count * 8
