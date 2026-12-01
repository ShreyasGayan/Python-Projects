str1 = input("Enter first string: ")
str2 = input("Enter second string: ")
n = int(input ("Enter n: "))

print("Swaped first: " + str2[:n] + str1[n:])
print("Swaped second: " + str1[:n] + str2[n:])