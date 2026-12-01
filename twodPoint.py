from math import sqrt

class twoD:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return sqrt((self.x-other.x)**2+(self.y-other.y)**2)

    def __str__(self):
        return (
            f"X={self.x}"
            f"Y={self.y}"
        )


P1 = twoD(10, 20)
P2 = twoD(30, 40)
print(P1.distance(P2))