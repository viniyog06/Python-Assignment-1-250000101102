# Write a program to calculate the volume of a cube and a cuboid.

print("1. Cube")
print("2. Cuboid")

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    side = float(input("Enter side of cube: "))
    volume = side ** 3
    print("Volume of Cube =", volume)

elif choice == 2:
    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))
    height = float(input("Enter height: "))

    volume = length * breadth * height
    print("Volume of Cuboid =", volume)

else:
    print("Invalid Choice!")