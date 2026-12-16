# Problem: 404. Sum of Left Leaves
# Link: https://leetcode.com/problems/sum-of-left-leaves/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sum-of-left-leaves/submissions/901199853/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode) -> int:
        self.sum_left = 0
        
        self.traverse(root, False)
        
        return self.sum_left
        
        
    def traverse(self, root, is_left):
        if not root:
            return
        
        if is_left and not root.left and not root.right:
            self.sum_left += root.val            
        
        self.traverse(root.left, True)
        self.traverse(root.right, False)
