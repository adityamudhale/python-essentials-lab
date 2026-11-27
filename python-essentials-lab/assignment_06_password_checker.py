# Assignment 6 - Password checker (CO3)
# Use dummy passwords only for this classroom exercise.
def is_strong_password(p):
    upper = any(c.isupper() for c in p)
    lower = any(c.islower() for c in p)
    digit = any(c.isdigit() for c in p)
    return len(p) >= 8 and upper and lower and digit

while True:
    p = input("Enter dummy password (or stop): ")
    if p.lower() == "stop":
        print("Exiting the password checker.")
        break
    if is_strong_password(p):
        print("Strong password")
    else:
        print("Weak password")
