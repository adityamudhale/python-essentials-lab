# Assignment 5 - Student and class average (CO3)
n = int(input("Enter number of students: "))
class_total = 0
if n > 0:
    for i in range(n):
        total = 0
        for j in range(5):
            marks = float(input("Enter marks: "))
            total += marks
        avg = total / 5
        print("Student", i + 1, "Average:", avg)
        class_total += avg
    print("Class average:", class_total / n)
else:
    print("Invalid student count")
