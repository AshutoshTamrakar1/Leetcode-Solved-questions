# Problem: 1290. Convert Binary Number in a Linked List to Integer
# Link: https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/submissions/901075012/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode) -> int:
        result = 0
        
        while head:
            result = result * 2 + head.val
            head = head.next
                
        return result
