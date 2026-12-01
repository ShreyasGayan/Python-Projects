from twodPoint import twoD
from math import sqrt

class threeD:
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def distance(self, other):
        return sqrt((self.x-other.x)**2 + (self.y-other.y)**2 + (self.z-other.z)**2)

    def __str__(self):
        return(
            f"X={self.x}"
            f"Y={self.y}"
            f"Z={self.z}"
        )