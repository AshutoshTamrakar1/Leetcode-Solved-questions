# Problem: 1603. Design Parking System
# Link: https://leetcode.com/problems/design-parking-system/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/design-parking-system/submissions/902425536/

class ParkingSystem:
  def __init__(self, big, medium, small):
    self.slots = {1: big, 2: medium, 3: small}
 
  def addCar(self, carType):
    
    if self.slots[carType] == 0:
        return False
    else:
        self.slots[carType] -= 1
        return True

        


# Your ParkingSystem object will be instantiated and called as such:
# obj = ParkingSystem(big, medium, small)
# param_1 = obj.addCar(carType)
