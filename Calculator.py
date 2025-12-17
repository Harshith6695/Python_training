while True:
    print("\nMenu")
    print("i. Add")
    print("ii. Subtract")
    print("iii. Multiply")
    print("iv. Divide")
    print("v. Exit")

    choice = input("Enter your choice: ").lower()

    if choice == 'v':
        print("Exiting calculator...")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == 'i':
        result = a + b
    elif choice == 'ii':
        result = a - b
    elif choice == 'iii':
        result = a * b
    elif choice == 'iv':
        if b != 0:
            result = a / b
        else:
            print("Error: Division by zero")
            continue
    else:
        print("Invalid choice")
        continue

    print("Result =", result)
