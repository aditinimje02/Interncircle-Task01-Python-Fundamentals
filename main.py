
# Interncircle Internship - Task 1
# Python Calculator and Unit Converter


# 1. Basic Calculator
def calculator():
    print("\n--- Basic Calculator ---")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except ValueError:
            print("Invalid input! Please enter a number.")

    while True:
        operator = input("Enter operator (+, -, *, /): ")

        if operator in ['+', '-', '*', '/']:
            break
        else:
            print("Invalid operator! Try again.")

    while True:
        try:
            num2 = float(input("Enter second number: "))

            if operator == '/' and num2 == 0:
                print("Cannot divide by zero!")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    else:
        result = num1 / num2

    print("Result:", result)


# 2. KM to Miles Conversion
def km_to_miles():
    print("\n--- KM to Miles Converter ---")

    while True:
        try:
            km = float(input("Enter distance in kilometers: "))

            if km < 0:
                print("Distance cannot be negative!")
                continue

            break

        except ValueError:
            print("Invalid input! Enter a valid number.")

    miles = km * 0.621371

    print("Distance in miles:", round(miles, 2))


# 3. Celsius to Fahrenheit Conversion
def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit Converter ---")

    while True:
        try:
            celsius = float(input("Enter temperature in Celsius: "))
            break

        except ValueError:
            print("Invalid input! Enter a valid number.")

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


# 4. Main Menu
def main():

    while True:
        print("\n================================")
        print("   INTERN CIRCLE PYTHON TOOL")
        print("================================")
        print("1. Basic Calculator")
        print("2. KM to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            calculator()

        elif choice == '2':
            km_to_miles()

        elif choice == '3':
            celsius_to_fahrenheit()

        elif choice == '4':
            print("\nThank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1-4.")


# Program Execution
if __name__ == "__main__":
    main()
