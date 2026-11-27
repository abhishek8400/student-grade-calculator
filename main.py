student_name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

average = (maths + science + english) / 3

print("Student:", student_name)git add
print("Average:", round(average, 2))

if average >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")
print("Thanks for using my Application")
