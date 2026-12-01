with open("hello.txt", "r") as f:
    content = f.read()
    words = content.split(" ")
    lines = f.readlines()

print(f"Charecters = {len(content)}, Lines = {len(lines)}, Words = {len(words)}")