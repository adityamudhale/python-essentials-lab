# Assignment 8 - Area of different shapes (CO4)
import math

def calculate_area(shape, a, b=0):
    if shape == "circle":
        return math.pi * a * a
    elif shape == "rectangle":
        return a * b
    elif shape == "triangle":
        return 0.5 * a * b
    else:
        return "Invalid shape"

print("Circle:", calculate_area("circle", 5))
print("Rectangle:", calculate_area("rectangle", 5, 4))
print("Triangle:", calculate_area("triangle", 5, 4))
