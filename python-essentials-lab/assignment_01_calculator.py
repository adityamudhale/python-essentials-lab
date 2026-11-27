# Assignment 1 - Calculator (CO1)
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero")
    if input("Advanced operations? (yes/no): ").lower() == "yes":
        print("Power:", a ** b)
        if b != 0:
            print("Modulus:", a % b)
        else:
            print("Modulus by zero is undefined")
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
except OverflowError:
    print("Result is too large")
