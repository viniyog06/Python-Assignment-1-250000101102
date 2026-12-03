#  Write a program to swap two variables using a temporary variable

a = 5
b = 10

print("Before swapping:")
print("Value of a:", a)
print("Value of b:", b)

temp = a
a = b
b = temp

print("After swapping:")
print("Value of a:", a)
print("Value of b:", b)