# Assignment 4 - Substring searching (CO2)
a = input("Enter main string: ")
b = input("Enter secret message: ")

if b in a:
    print("Substring found!")
else:
    print("Substring not found!")

if a == b:
    print("Strings are equal")
else:
    print("Strings are not equal")
