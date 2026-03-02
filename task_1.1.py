text = input("Enter a text: ").lower()
count = 0
for char in text:
    if char == "b":
        count += 1
print("B", count, "times")