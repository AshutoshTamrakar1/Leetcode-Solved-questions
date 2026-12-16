# Problem: 1598. Crawler Log Folder
# Link: https://leetcode.com/problems/crawler-log-folder/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/crawler-log-folder/submissions/1320655859?envType=daily-question&envId=2024-07-10

class Solution:
    def minOperations(self, logs: List[str]) -> int:
        folders = 0
        for i in logs:
            if i == '../':
                folders = max(0, folders-1)
            elif i != './':
                folders += 1
        return folders
