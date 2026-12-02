def uppercase():
    string1 = ""
    for letter in sentence:
        if letter.isupper():
            string1 = string1 + letter
    return(string1)

sentence = input("Enter a string of letters: ")
uppercase()
print(uppercase())