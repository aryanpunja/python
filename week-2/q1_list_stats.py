print("Numbers-")
numbers = [int(x) for x in input().split()]
print("Maximum =",max(numbers))
print("Minimum =",min(numbers))
print("Sum =",sum(numbers))
print("Average =",sum(numbers)/len(numbers))

x = int(input("Occurrence(s) of: "))
print(numbers.count(x))
