1. Roots of a Quadratic Equation
Python
import cmath

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

if a == 0:
    print("Not a quadratic equation.")
else:
    d = (b ** 2) - (4 * a * c)
    root1 = (-b - cmath.sqrt(d)) / (2 * a)
    root2 = (-b + cmath.sqrt(d)) / (2 * a)
    print(f"The roots are {root1} and {root2}")
2. Prime Number Operations (Using Functions)
Python
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def primes_till_n(n):
    return [x for x in range(2, n + 1) if is_prime(x)]

def first_n_primes(n):
    primes = []
    candidate = 2
    while len(primes) < n:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes

n = int(input("Enter a number n: "))
print(f"a. Is {n} prime?: {is_prime(n)}")
print(f"b. Primes till {n}: {primes_till_n(n)}")
print(f"c. First {n} primes: {first_n_primes(n)}")
3. Pyramid and Reverse Pyramid of *
Python
rows = int(input("Enter number of rows: "))

print("Pyramid:")
for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)

print("\nReverse Pyramid:")
for i in range(rows, 0, -1):
    print(" " * (rows - i) + "* " * i)
4. Character Classification & Digit-to-Word
Python
ch = input("Enter a single character: ")

digit_names = {
    '0': 'ZERO', '1': 'ONE', '2': 'TWO', '3': 'THREE', '4': 'FOUR',
    '5': 'FIVE', '6': 'SIX', '7': 'SEVEN', '8': 'EIGHT', '9': 'NINE'
}

if len(ch) != 1:
    print("Please enter exactly one character.")
elif ch.isalpha():
    print("It is a letter.")
    if ch.isupper():
        print("It is an uppercase letter.")
    else:
        print("It is a lowercase letter.")
elif ch.isdigit():
    print("It is a numeric digit.")
    print(f"Digit in text: {digit_names[ch]}")
else:
    print("It is a special character.")
5. String Operations
Python
s = input("Enter a string: ")
ch = input("Enter the target character: ")
new_ch = input("Enter the replacement character: ")

# a. Frequency of a character
print("a. Frequency:", s.count(ch))

# b. Replace a character by another character
print("b. After replacement:", s.replace(ch, new_ch))

# c. Remove the first occurrence of a character
print("c. First occurrence removed:", s.replace(ch, "", 1))

# d. Remove all occurrences of a character
print("d. All occurrences removed:", s.replace(ch, ""))
6. Swap First n Characters of Two Strings
Python
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
n = int(input("Enter number of characters to swap (n): "))

if n > len(s1) or n > len(s2):
    print("n exceeds the length of one or both strings.")
else:
    new_s1 = s2[:n] + s1[n:]
    new_s2 = s1[:n] + s2[n:]
    print("New first string:", new_s1)
    print("New second string:", new_s2)
7. Find All Occurrences of Substring
Python
def find_occurrences(main_str, sub_str):
    indices = []
    start = 0
    while True:
        idx = main_str.find(sub_str, start)
        if idx == -1:
            break
        indices.append(idx)
        start = idx + 1
    return indices if indices else -1

s1 = input("Enter main string: ")
s2 = input("Enter substring to search: ")
print("Result:", find_occurrences(s1, s2))
8. Cubes of Even Integers from Mixed List
Python
mixed_list = [1, 2, 'hello', 4, 3.5, 6, True, 7, 8]

# Note: isinstance(x, int) and not isinstance(x, bool) excludes booleans (since True == 1)
# a. Using 'for' loop
cubes_loop = []
for item in mixed_list:
    if isinstance(item, int) and not isinstance(item, bool) and item % 2 == 0:
        cubes_loop.append(item ** 3)

# b. Using list comprehension
cubes_comp = [
    item ** 3 for item in mixed_list
    if isinstance(item, int) and not isinstance(item, bool) and item % 2 == 0
]

print("a. Using for loop:", cubes_loop)
print("b. Using list comprehension:", cubes_comp)
9. File Handling Operations
(Ensure a file named sample.txt exists in the same directory before running.)

Python
filename = "sample.txt"

with open(filename, "r", encoding="utf-8") as f:
    content = f.read()
    f.seek(0)
    lines = f.readlines()

# a. Total characters, words, and lines
words = content.split()
print(f"a. Characters: {len(content)}, Words: {len(words)}, Lines: {len(lines)}")

# b. Frequency of each character using a dictionary
char_freq = {}
for ch in content:
    char_freq[ch] = char_freq.get(ch, 0) + 1
print("b. Character frequency:", char_freq)

# c. Print words in reverse order
print("c. Words in reverse order:", " ".join(words[::-1]))

# d. Copy even lines to 'File1' and odd lines to 'File2' (1-based line indexing)
with open("File1", "w", encoding="utf-8") as f1, open("File2", "w", encoding="utf-8") as f2:
    for idx, line in enumerate(lines, start=1):
        if idx % 2 == 0:
            f1.write(line)
        else:
            f2.write(line)
print("d. Even lines copied to 'File1' and odd lines copied to 'File2'.")
10. Dictionary of Cubes (1 to 5)
Python
def print_cube_dict():
    cubes = {x: x ** 3 for x in range(1, 6)}
    print(cubes)

print_cube_dict()
11. Tuple Operations
Python
t1 = (1, 2, 5, 7, 9, 2, 4, 6, 8, 10)

# a. Print half the values in one line and the other half in the next line
mid = len(t1) // 2
print("a. First half:", t1[:mid])
print("   Second half:", t1[mid:])

# b. Another tuple whose values are even numbers in t1
even_tuple = tuple(x for x in t1 if x % 2 == 0)
print("b. Even numbers tuple:", even_tuple)

# c. Concatenate t2 = (11, 13, 15) with t1
t2 = (11, 13, 15)
t3 = t1 + t2
print("c. Concatenated tuple:", t3)

# d. Maximum and minimum value from this tuple
print(f"d. Max: {max(t3)}, Min: {min(t3)}")
12. Employee Class
Python
import sys

class Employee:
    count = 0

    def __init__(self, emp_no, name, dept, basic, da, hra):
        if basic < 0 or da < 0 or hra < 0:
            print("Error: Basic, DA, and HRA cannot be negative. Terminating program.")
            sys.exit(1)
        self.emp_no = emp_no
        self.name = name
        self.dept = dept
        self.basic = basic
        self.da = da
        self.hra = hra
        Employee.count += 1

    def salary(self):
        return self.basic + self.da + self.hra

    def __str__(self):
        return (
            f"Emp No: {self.emp_no} | Name: {self.name} | Dept: {self.dept} | "
            f"Basic: {self.basic} | DA: {self.da} | HRA: {self.hra} | "
            f"Total Salary: {self.salary()}"
        )

    def __del__(self):
        Employee.count -= 1

# Example usage
e1 = Employee(101, "Aarav", "IT", 40000, 8000, 5000)
e2 = Employee(102, "Diya", "HR", 35000, 7000, 4500)
print(e1)
print(e2)
print("Active Employee objects:", Employee.count)
del e1
print("Active Employee objects after deletion:", Employee.count)
13. 2DPoint Class
Python
import math

class Point2D:  # Note: Python identifiers cannot start with a digit, so 'Point2D' is used
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def __str__(self):
        return f"({self.x}, {self.y})"

p1 = Point2D(3, 4)
p2 = Point2D(0, 0)
print("Point 1:", p1)
print("Point 2:", p2)
print("Distance:", p1.distance(p2))
14. 3DPoint Class (Inheriting from Point2D and Overriding distance)
Python
import math

class Point2D:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def __str__(self):
        return f"({self.x}, {self.y})"

class Point3D(Point2D):
    def __init__(self, x=0.0, y=0.0, z=0.0):
        super().__init__(x, y)
        self.z = z

    def distance(self, other):
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            (self.z - other.z) ** 2
        )

    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"

p1 = Point3D(1, 2, 3)
p2 = Point3D(4, 6, 8)
print("3D Point 1:", p1)
print("3D Point 2:", p2)
print("3D Distance:", p1.distance(p2))
15. Exception Handling for Name Input
Python
class InvalidNameError(Exception):
    """Raised when a name contains digits or special characters."""
    pass

try:
    name = input("Enter your name: ").strip()
    if not name:
        raise ValueError("Name cannot be empty.")
    
    # Allow alphabets and spaces only
    for ch in name:
        if not (ch.isalpha() or ch.isspace()):
            raise InvalidNameError(
                f"Invalid character '{ch}' detected. Name must contain only letters."
            )
    print(f"Valid name accepted: {name}")

except (InvalidNameError, ValueError) as e:
    print("Error:", e)