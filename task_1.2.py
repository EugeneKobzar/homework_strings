name = input("Enter your name: ")
if name[1:].islower() and name[0].isupper() and name.isalpha():
    print("Valid!")
else:
    print("Invalid!")