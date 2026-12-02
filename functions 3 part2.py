def uppercase():
    string1 = ""
    for letter in sentence:
        if letter.isupper():
            string1 = string1 + letter
    return(string1)

def lowercase():
    string1 = ""
    for letter in sentence:
        if letter.islower():
            string1 = string1 + letter
    return(string1)

def digit():
    string1 = ""
    for letter in sentence:
        if letter.isdigit():
            string1 = string1 + letter
    return(string1)

sentence = input("Enter text and / or numbers: ")
option = int(input("Choose an option: 1, 2,  3:"))
if option == 1:
    uppercase()
    print(uppercase())
elif option == 2:
    lowercase()
    print(lowercase())
elif option == 3:
    digit()
    print(digit())