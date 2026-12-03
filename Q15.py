# Write a program to calculate the total and average of five subject marks

marks = []
for i in range(5):
    mark = float(input(f"Enter the marks for subject {i+1}: "))
    marks.append(mark)

total = sum(marks)
average = total / 5
print("Total marks:", total)
print("Average marks:", average)