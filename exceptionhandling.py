class InvalidName(Exception):
    "Invalid name entered"
    pass

try:
    name = input("Enter yor name: ")
    words = name.split(" ")
    if not name:
        raise ValueError("Name cannot be empty")

    for word in words:
        if not word.isalpha():
            raise InvalidName("Name can only be alphabet")
except (NameError, ValueError) as e:
    print("Error: ", e)
