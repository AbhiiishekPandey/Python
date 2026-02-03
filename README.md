# 🔢 Menu-Driven Calculator

A simple yet comprehensive menu-driven calculator built in Python that performs various mathematical operations through an interactive command-line interface.

## ✨ Features

- **Six Mathematical Operations**:
  - ➕ Addition
  - ➖ Subtraction
  - ✖️ Multiplication
  - ➗ Division
  - 🔺 Power (Exponentiation)
  - 📐 Modulus

- **User-Friendly Interface**:
  - Clear, formatted menu display
  - Interactive prompts
  - Beautiful output formatting with emojis
  - Option to perform multiple calculations

- **Robust Error Handling**:
  - Input validation for numeric values
  - Division by zero protection
  - Modulus by zero protection
  - Graceful handling of invalid menu choices
  - Keyboard interrupt handling (Ctrl+C)

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system

### Installation

1. Clone this repository:
```bash
git clone https://github.com/AbhiiishekPandey/Python.git
cd Python
```

2. Run the calculator:
```bash
python calculator.py
```

## 💻 Usage

1. **Start the program**: Run `python calculator.py`

2. **Select an operation**: Choose from the menu (1-7)
   ```
   1. Addition (+)
   2. Subtraction (-)
   3. Multiplication (*)
   4. Division (/)
   5. Power (^)
   6. Modulus (%)
   7. Exit
   ```

3. **Enter numbers**: Input two numbers when prompted

4. **View result**: The calculator displays the operation and result

5. **Continue or Exit**: Choose to perform another calculation or exit

### Example

```
Enter your choice (1-7): 1
Enter first number: 15
Enter second number: 25

──────────────────────────────────────────────────
📊 Result: 15.0 + 25.0 = 40.0
──────────────────────────────────────────────────

Do you want to perform another calculation? (y/n): n
```

## 🏗️ Code Structure

The project follows clean coding principles with:

- **Modular Functions**: Each operation is implemented as a separate function
- **Input Validation**: Comprehensive error handling for user inputs
- **Clean Architecture**: Well-organized code with clear separation of concerns
- **Documentation**: Detailed comments and docstrings

## 📝 Functions

| Function | Description |
|----------|-------------|
| `add(a, b)` | Returns the sum of two numbers |
| `subtract(a, b)` | Returns the difference between two numbers |
| `multiply(a, b)` | Returns the product of two numbers |
| `divide(a, b)` | Returns the quotient (with zero-division check) |
| `power(a, b)` | Returns a raised to the power of b |
| `modulus(a, b)` | Returns the remainder (with zero-modulus check) |
| `display_menu()` | Shows the calculator menu |
| `get_numbers()` | Gets and validates user input |
| `main()` | Main program loop |

## 🛡️ Error Handling

- **Invalid Input**: Prompts user to enter valid numbers if non-numeric input is detected
- **Division by Zero**: Returns error message instead of crashing
- **Modulus by Zero**: Returns error message for invalid operations
- **Invalid Menu Choice**: Guides user to select valid options (1-7)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 👨‍💻 Author

**Abhishek Pandey**
- GitHub: [@AbhiiishekPandey](https://github.com/AbhiiishekPandey)

## 📄 License

This project is open source and available under the MIT License.

## 🌟 Show your support

Give a ⭐️ if you like this project!

---

**Built with ❤️ using Python**
