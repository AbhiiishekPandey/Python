"""
Menu-Driven Calculator (Simple Version)
"""

def calculate(a, b, choice):
    if choice == '1':
        return a + b, f"{a} + {b}"
    if choice == '2':
        return a - b, f"{a} - {b}"
    if choice == '3':
        return a * b, f"{a} * {b}"
    if choice == '4':
        if b == 0:
            return "Error: Cannot divide by zero!", ""
        return a / b, f"{a} / {b}"
    if choice == '5':
        return a ** b, f"{a} ^ {b}"
    if choice == '6':
        if b == 0:
            return "Error: Modulus by zero!", ""
        return a % b, f"{a} % {b}"

def menu():
    print("""
==============================
 MENU-DRIVEN CALCULATOR
==============================
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Power
6. Modulus
7. Exit
==============================
""")

while True:
    menu()
    choice = input("Enter choice (1-7): ")

    if choice == '7':
        print("Goodbye 👋")
        break

    if choice not in ['1','2','3','4','5','6']:
        print("Invalid choice ❌")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Enter valid numbers ❌")
        continue

    result, operation = calculate(a, b, choice)

    print("------------------------------")
    print(f"Result: {operation} = {result}")
    print("------------------------------")

    if input("Continue? (y/n): ").lower() != 'y':
        print("Goodbye 👋")
        break
