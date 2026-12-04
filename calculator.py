while True :
    print ("\n---- CALCULATOR MENU ----")
    print("\n1. Addition" )  
    print("2. Subtraction ")
    print("3. Multiplication ")
    print("4.  Division ")
    print("5. Exit program ")
    choice = int(input("\nChoose an option (1-5) : "))
    if choice == 1:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 + num2  #addition
        print(f"\nThe sum of {num1} and {num2} is: {result}")
    elif choice == 2:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 - num2 #subtraction
        print(f"\nThe difference of {num1} and {num2} is: {result}")
    elif choice == 3:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 * num2 #multiplication    
        print(f"\nThe product of {num1} and {num2} is: {result}")
    elif choice == 4:
        num1 = float(input("\nEnter first number or Dividend: "))
        num2 = float(input("Enter second number or Divisor: "))
        if num2 != 0:  #division if secand number is not zero
            result = num1 / num2
            print(f"\nThe quotient of {num1} and {num2} is: {result}")
        else:           #divison is not posible bcz second number is zero
            print("\nError: Division by zero is not allowed.")
    elif choice == 5:
        print("\nExiting program. Thank you! ")
        break
    else:
        print("\nInvalid choice. Please try again.")
    print()