# Write a program to create a dictionary containing five countries and their capitals.

countries_and_capitals = {}

for i in range(5):
    country = input(f"Enter country {i+1}: ")
    capital = input(f"Enter capital of {country}: ")
    countries_and_capitals[country] = capital

print("Countries and Capitals:", countries_and_capitals)

