#  Write a program to demonstrate the use of the id() function for different variables.

name = "John Doe"
my_list = [1, 2, 3, 4, 5]
my_tuple = (1, 2, 3, 4, 54)
my_dict = {"a": 1, "b": 2, "c": 3}

print("ID of name:", id(name))
print("ID of my_list:", id(my_list))
print("ID of my_tuple:", id(my_tuple))
print("ID of my_dict:", id(my_dict))