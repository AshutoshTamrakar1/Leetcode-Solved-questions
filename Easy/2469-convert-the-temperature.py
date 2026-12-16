# Problem: 2469. Convert the Temperature
# Link: https://leetcode.com/problems/convert-the-temperature/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/convert-the-temperature/submissions/876274105/

class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        kelvin = round(celsius + 273.15, 5)
        fahrenheit = celsius * 1.80 + 32.00
        ans = [kelvin, fahrenheit]
        return ans
