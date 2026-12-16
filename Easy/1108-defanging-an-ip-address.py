# Problem: 1108. Defanging an IP Address
# Link: https://leetcode.com/problems/defanging-an-ip-address/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/defanging-an-ip-address/submissions/860612884/

class Solution:
    def defangIPaddr(self, address: str) -> str:
        ip = address.replace(".","[.]")
        return ip
