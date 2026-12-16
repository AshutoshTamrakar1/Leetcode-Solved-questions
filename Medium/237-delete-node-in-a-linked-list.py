# Problem: 237. Delete Node in a Linked List
# Link: https://leetcode.com/problems/delete-node-in-a-linked-list/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/delete-node-in-a-linked-list/submissions/906693586/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        

        node.val = node.next.val
        node.next = node.next.next
