text = input("Enter a text: ")
words = text.split()
if all(word.isalpha() for word in words):
    longest = ""
    for word in words:
        if word.isalpha():
            if len(word) > len(longest):
                longest = word
    print(longest)
else:
    print("Invalid input")