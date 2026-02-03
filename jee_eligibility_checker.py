"""
JEE Exam Eligibility Checker
Eligibility: Class 12 Percentage >= 75%
"""

def get_name():
    while True:
        name = input("Enter Student Name: ").strip()
        if name and name.replace(" ", "").isalpha():
            return name
        print("Invalid name! Letters only.\n")

def get_percentage():
    while True:
        try:
            p = float(input("Enter Class 12 Percentage: "))
            if 0 <= p <= 100:
                return p
            print("Percentage must be between 0 and 100.\n")
        except ValueError:
            print("Enter a valid number.\n")

def check_eligibility(p):
    return p >= 75

def main():
    print("\n====== JEE ELIGIBILITY CHECKER ======\n")

    name = get_name()
    percentage = get_percentage()

    print("\n---------- RESULT ----------")
    print(f"Name       : {name}")
    print(f"Percentage : {percentage}%")

    if check_eligibility(percentage):
        print("Status     : ✅ ELIGIBLE for JEE")
    else:
        print("Status     : ❌ NOT ELIGIBLE for JEE")
        print(f"Short by   : {75 - percentage}%")

    print("----------------------------\n")

    if input("Check another student? (y/n): ").lower() == 'y':
        main()
    else:
        print("Thank you! Best of luck 🎓")

if __name__ == "__main__":
    main()
