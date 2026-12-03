# Write a program to convert distance from kilometers to meters and centimeters.

kilometers = float(input("Enter distance in kilometers: "))
meters = kilometers * 1000
centimeters = kilometers * 100000

print(f"{kilometers} kilometers is equal to {meters} meters and {centimeters} centimeters")