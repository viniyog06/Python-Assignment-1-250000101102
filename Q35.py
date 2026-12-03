# Write a proram to create a tuple contaning different data types and display it


name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
student = input("Are you a student? (yes/no): ").lower() == "yes"

data = (name, age, height, student)

print("Tuple:", data)