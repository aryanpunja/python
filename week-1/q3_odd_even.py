def odd_and_even():
    numbers = range(1, 101)
    print(*numbers[::2])
    print("Sum of evens:", sum(numbers[1::2]))


odd_and_even()
