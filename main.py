import csv
import os

name = input("Enter student full name: ")
Subjects = ["Python","Database", "Maths", "English", "Computer"]

m1 = int(input("Enter marks in Subject 1: "))
m2 = int(input("Enter marks in Subject 2: "))
m3 = int(input("Enter marks in Subject 3: "))
m4 = int(input("Enter marks in Subject 4: "))
m5 = int(input("Enter marks in Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5
cgpa = average / 9.5

print("\n----- Student Report -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"
result = "PASS" if average>= 35 else "FAIL"

print("Grade:", grade)

file_name = "Student_result.csv"
file_exists = os.path.exists(file_name)

with open(file_name,"a",newline = "")as file: 
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Student Name"
            "Total Marks"
            "Average"
            "Grade"
            "Results"
            ])
        writer.writerow([
            name,
            total,
            round(average,2),
            grade,
            result 
    ])
print("\nResult has been saved to student_results.csv")