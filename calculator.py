"""
Menu-Driven Calculator
A simple calculator with multiple operations accessible through a menu interface.
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract second number from first"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide first number by second"""
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b

def power(a, b):
    """Raise first number to the power of second"""
    return a ** b

def modulus(a, b):
    """Find modulus of two numbers"""
    if b == 0:
        return "Error: Cannot perform modulus with zero!"
    return a % b

def display_menu():
    """Display the calculator menu"""
    print("\n" + "="*50)
    print("         MENU-DRIVEN CALCULATOR")
    print("="*50)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Modulus (%)")
    print("7. Exit")
    print("="*50)

def get_numbers():
    """Get two numbers from user with error handling"""
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            return num1, num2
        except ValueError:
            print("Invalid input! Please enter valid numbers.")

def main():
    """Main function to run the calculator"""
    print("\n🔢 Welcome to the Menu-Driven Calculator! 🔢\n")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '7':
                print("\n✅ Thank you for using the calculator! Goodbye! 👋\n")
                break
            
            if choice not in ['1', '2', '3', '4', '5', '6']:
                print("\n❌ Invalid choice! Please select a number between 1 and 7.")
                continue
            
            # Get numbers from user
            num1, num2 = get_numbers()
            
            # Perform the selected operation
            if choice == '1':
                result = add(num1, num2)
                operation = f"{num1} + {num2}"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = f"{num1} - {num2}"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = f"{num1} × {num2}"
            elif choice == '4':
                result = divide(num1, num2)
                operation = f"{num1} ÷ {num2}"
            elif choice == '5':
                result = power(num1, num2)
                operation = f"{num1} ^ {num2}"
            elif choice == '6':
                result = modulus(num1, num2)
                operation = f"{num1} % {num2}"
            
            # Display result
            print(f"\n{'─'*50}")
            print(f"📊 Result: {operation} = {result}")
            print(f"{'─'*50}")
            
            # Ask if user wants to continue
            continue_choice = input("\nDo you want to perform another calculation? (y/n): ").strip().lower()
            if continue_choice != 'y':
                print("\n✅ Thank you for using the calculator! Goodbye! 👋\n")
                break
                
        except KeyboardInterrupt:
            print("\n\n✅ Calculator interrupted. Goodbye! 👋\n")
            break
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()
