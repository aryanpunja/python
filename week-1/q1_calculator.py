def calculator(x, y):
    print("Sum:", x + y)
    print("Difference:", x - y)
    print("Product:", x * y)
    print("Quotient:", x / y if y != 0 else "undefined")


calculator(float(input("x: ")), float(input("y: ")))
