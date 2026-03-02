text = input("Print your text: ")
for length in range(1, len(text) + 1):
    if len(text) % length == 0:
        word = text[:length]
        result = ""
        while len(result) < len(text):
            result = result + word
        if result == text:
            print("The most common word is: ", word)
            break