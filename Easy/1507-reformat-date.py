# Problem: 1507. Reformat Date
# Link: https://leetcode.com/problems/reformat-date/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/reformat-date/submissions/874884363/

class Solution:
    def reformatDate(self, date: str) -> str:
        l = date.split()
        d = ''.join(x for x in l[0] if x.isdigit())
        months = {1:"Jan", 2:"Feb", 3:"Mar", 4:"Apr", 5: "May", 6: "Jun", 7:"Jul", 8:"Aug", 9:"Sep", 10:"Oct", 11:"Nov", 12:"Dec"}
        m = list(filter(lambda x: months[x] == l[1], months))[0]
        y = l[2]
        return str(y)+'-'+str('%02d' %int(m))+'-'+str('%02d' %int(d))
