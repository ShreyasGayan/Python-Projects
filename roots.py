import math

def root(a,b,c):

    if a == 0:
        print("Not a quadratic equation")
    
    d = b**2 - 4*a*c
    if d < 0:
        print("No real solution")
    print((-b+math.sqrt(d)) / (2*a))
    print((-b-math.sqrt(d)) / (2*a))
root(1,-7,10)

