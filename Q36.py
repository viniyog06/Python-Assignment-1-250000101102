# Write a program to create a dictionary containing student details such as roll number, name and marks
roll_number = input("Enter roll number: ")
name = input("Enter name: ")
marks = float(input("Enter marks: "))

student_details = {
    "Roll Number": roll_number,
    "Name": name,
    "Marks": marks
}

print("Student Details:", student_details)