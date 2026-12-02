def removespaces():
    for letter in word:
        newstring = ""
        if letter.isdigit() == True:
            newstring = newstring + letter 
        elif letter.isdigit() == True:
            newstring = newstring + letter
        else:
            newstring = newstring + "\n"
    return(newstring)
            
            
            
word = input("Enter letters and numbers: ")
removespaces()
print(removespaces())