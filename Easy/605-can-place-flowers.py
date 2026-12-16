# Problem: 605. Can Place Flowers
# Link: https://leetcode.com/problems/can-place-flowers/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/can-place-flowers/submissions/1337084605?envType=study-plan-v2&envId=leetcode-75

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        l = len(flowerbed)
        p = 0
        for i in range(l):
            if flowerbed[i]==0:
                if ((i==0) or (flowerbed[i-1] == 0)) and ((i == l-1) or (flowerbed[i+1] == 0)):
                    flowerbed[i] = 1
                    p += 1


        return p >= n
