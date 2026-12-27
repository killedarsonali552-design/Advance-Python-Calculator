import math

def calculator():

    while True:

        print("\n===== ADVANCED PYTHON CALCULATOR =====")

        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power (**)")
        print("7. Square Root")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "8":
            print("Thank you for using Calculator!")
            break

        try:

            if choice == "7":

                num = float(input("Enter a number: "))

                if num < 0:
                    print("Cannot calculate square root of negative number.")
                else:
                    print("Result:", math.sqrt(num))

            elif choice in ["1", "2", "3", "4", "5", "6"]:

                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    print("Result:", num1 + num2)

                elif choice == "2":
                    print("Result:", num1 - num2)

                elif choice == "3":
                    print("Result:", num1 * num2)

                elif choice == "4":
                    if num2 != 0:
                        print("Result:", num1 / num2)
                    else:
                        print("Error: Cannot divide by zero!")

                elif choice == "5":
                    if num2 != 0:
                        print("Result:", num1 % num2)
                    else:
                        print("Error: Cannot divide by zero!")

                elif choice == "6":
                    print("Result:", num1 ** num2)

            else:
                print("Invalid choice! Please select 1 to 8.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


calculator()