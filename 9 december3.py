number1 = int(input("Enter your first number: "))
number2 = int(input("Enter your second number: "))
solution = 0
stringnumber2 = str(number2)
the = ""
for x in range (0, number2):
    solution = solution + number1
    the = "+"+stringnumber2+the
print(the, "=", solution)


