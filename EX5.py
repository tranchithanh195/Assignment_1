def tinh_toan():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number : "))
    total = a + b + c
    product = a * b * c
    average = total / 3

    return total, product, average

total_again = tinh_toan()
print("The total is", total_again[0])
print("The product is", total_again[1])

