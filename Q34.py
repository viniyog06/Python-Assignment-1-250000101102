# Write a program to create a tuple contaning the names of five programming languages.

languages = []

for i in range(5):
    lang = input(f"Enter programming language {i+1}: ")
    languages.append(lang)

languages = tuple(languages)

print("Programming Languages:", languages)