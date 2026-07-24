import math

history = []

while True:
    print("\n===== Scientific Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Factorial")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Logarithm (base 10)")
    print("12. Natural Log (ln)")
    print("13. Show History")
    print("14. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
                operation = f"{a} + {b} = {result}"

            elif choice == "2":
                result = a - b
                operation = f"{a} - {b} = {result}"

            elif choice == "3":
                result = a * b
                operation = f"{a} × {b} = {result}"

            elif choice == "4":
                if b == 0:
                    print("Error! Division by zero.")
                    continue
                result = a / b
                operation = f"{a} ÷ {b} = {result}"

            elif choice == "5":
                result = a ** b
                operation = f"{a}^{b} = {result}"

            print("Result:", result)
            history.append(operation)

        elif choice == "6":
            a = float(input("Enter a number: "))
            if a < 0:
                print("Cannot find square root of a negative number.")
                continue
            result = math.sqrt(a)
            operation = f"√{a} = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "7":
            n = int(input("Enter a positive integer: "))
            if n < 0:
                print("Factorial is not defined for negative numbers.")
                continue
            result = math.factorial(n)
            operation = f"{n}! = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "8":
            angle = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(angle))
            operation = f"sin({angle}°) = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "9":
            angle = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(angle))
            operation = f"cos({angle}°) = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "10":
            
            angle = float(input("Enter angle in degrees: "))
            if angle == 90: 
                print("undefined")
                continue
            result = math.tan(math.radians(angle))
            operation = f"tan({angle}°) = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "11":
            a = float(input("Enter a positive number: "))
            if a <= 0:
                print("Logarithm is defined only for positive numbers.")
                continue
            result = math.log10(a)
            operation = f"log({a}) = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "12":
            a = float(input("Enter a positive number: "))
            if a <= 0:
                print("Natural log is defined only for positive numbers.")
                continue
            result = math.log(a)
            operation = f"ln({a}) = {result}"
            print("Result:", result)
            history.append(operation)

        elif choice == "13":
            print("\n===== History =====")
            if history:
                for item in history:
                    print(item)
            else:
                print("No calculations yet.")

        elif choice == "14":
            print("Thank you for using the Scientific Calculator!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")