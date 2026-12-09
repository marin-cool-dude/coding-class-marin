code = int(input("Enter the product code: "))
quantity = int(input("Enter the purchase quantity"))

if code == 1:
    price = 0.50
    total = price * quantity
elif code == 2:
    price = 1
    total = price * quantity
elif code == 3:
    price = 4
    total = price * quantity
elif code == 5:
    price = 7
    total = price * quantity
elif code == 7:
    price = 8
    total = price * quantity
else:
    print("Invalid Code")