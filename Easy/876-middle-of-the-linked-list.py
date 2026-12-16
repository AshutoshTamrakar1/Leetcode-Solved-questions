# Problem: 876. Middle of the Linked List
# Link: https://leetcode.com/problems/middle-of-the-linked-list/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/middle-of-the-linked-list/submissions/901194505/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return head
        
        count = 0
        
        fast = head
        while fast != None:
            fast = fast.next
            count += 1
        
        mid = count // 2 + 1
        
        slow = head
        for i in range(1, mid):
            slow = slow.next
            
        return slow
