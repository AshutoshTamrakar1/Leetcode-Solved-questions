# Problem: 589. N-ary Tree Preorder Traversal
# Link: https://leetcode.com/problems/n-ary-tree-preorder-traversal/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/n-ary-tree-preorder-traversal/submissions/898121789/

"""
# Definition for a Node.
class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children
"""

class Solution:
    def preorder(self, root: 'Node') -> List[int]:
        if not root:
            return []

        stack = [root]
        result = []

        while len(stack):
            current = stack.pop()
            while current:
                result.append(current.val)
                for i in range(len(current.children) - 1, 0, -1):
                    stack.append(current.children[i])
                current = current.children[0] if len(current.children) else None

        return result
