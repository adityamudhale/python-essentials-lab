# Assignment 2 - Earth and Moon gravity (CO1)
EARTH = 9.81
MOON = 1.62
layout = "Weight of the object"

def weight(mass, gravity):
    return mass * gravity

mass = float(input("Enter mass in kg: "))
print(layout)
print("Earth:", round(weight(mass, EARTH), 2), "N")
print("Moon:", round(weight(mass, MOON), 2), "N")
print("Constant identifier: EARTH")
print("User-defined function: weight")
print("Layout data type:", type(layout).__name__)
print("Parameter: mass")
print("Arithmetic operator: *")
