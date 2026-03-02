text = str(input("Enter a text: "))
sum = 0
for char in text:
    code = ord(char)
    sum += code
print("The sum of letter code is:", sum)
