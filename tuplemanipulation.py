t1 = (1,2,5,7,9,2,4,6,8,10)

mid = len(t1)//2

print(t1[:mid])
print(t1[mid:])

t2 = tuple(i for i in t1 if i%2==0)
print(t2)

t3 = t1 + (11,13,15)
print(t3)

print(max(t3), min(t3))