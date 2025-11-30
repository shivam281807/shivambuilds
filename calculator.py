# Normal Calculator

while True:
    print("\n--- Normal Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus (%)")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "6":
        print("Exiting...")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice!")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result =", a + b)
    elif choice == "2":
        print("Result =", a - b)
    elif choice == "3":
        print("Result =", a * b)
    elif choice == "4":
        if b == 0:
            print("Error: Division by zero")
        else:
            print("Result =", a / b)
    elif choice == "5":
        print("Result =", a % b)
