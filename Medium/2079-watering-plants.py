# Problem: 2079. Watering Plants
# Link: https://leetcode.com/problems/watering-plants/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/watering-plants/submissions/880097825/

class Solution:
    def wateringPlants(self, plants: List[int], capacity: int) -> int:
        orgnl_cap = capacity
        step = 0
        for i in range(len(plants)):
            if capacity >= plants[i] :
                step +=1
                capacity = capacity - plants[i]
            elif capacity < plants[i]:
                step = step +( 2*i +1)
                capacity = orgnl_cap - plants[i]
        return step
