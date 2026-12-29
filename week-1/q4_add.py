def add(a, b):
    try:
        print(float(a) + float(b))
    except ValueError:
        print(a + b)


add(input("First: "), input("Second: "))
