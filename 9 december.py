numbers = 1
amount = 0
sum1 = 0
while numbers != 0:
    numbers = int(input("Enter a number: "))
    sum1 = sum1 + numbers
    amount = amount + 1

mean = sum1 / amount
print("You entered", amount, "numbers")
print("The sum is", sum1)
print("The mean is", mean)