def subtraction():
    solution = number1 - number2
    return(solution)

number1 = float(input("Enter a number: "))
number2 = float(input("Enter a number to subtract the first by:"))
reply = subtraction()
print(number1, "subtracted by", number2, "is", reply)