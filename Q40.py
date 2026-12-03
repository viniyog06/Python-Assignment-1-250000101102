# Write a program to demonstrate the use of Boolean variables.

age = int(input("Enter your age: "))
student = input("Are you a student? (yes/no): ").lower() == "yes"

is_adult = age >= 18

print("Is Adult:", is_adult)
print("Is Student:", student)
