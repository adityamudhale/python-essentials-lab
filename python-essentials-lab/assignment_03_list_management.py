# Assignment 3 - Assignment list (CO2)
a = ["Python", "DSA", "DBMS"]
print("Original:", a)
a.append(input("Add assignment: "))
b = input("Remove completed assignment: ")
if b in a:
    a.remove(b)
else:
    print("Assignment not found")
print("Updated:", a)
