def counting():
    total = 0
    for letter in string:
        total = total+1
    return total

reply = counting()
print("There are", reply, "letters in the word")