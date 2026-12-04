import mymath
while True :
    print("\n---- Math Menu ----")
    print("\n1) Factorial" )    #displaying the menu
    print("2) Prime Check ")
    print("3) Reverse Number ")
    print("4) Even Check ") 
    print("5) Exit ")
    choice = input("\nChoose an option: ")
    if choice == "1":
        num = int(input("\nEnter a number to find its factorial: "))
        result = mymath.factorial(num)
        print(f"The factorial of {num} is: {result}") 
    elif choice == "2":
        num = int(input("\nEnter a number to check whether it is prime or not: "))
        if mymath.is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")     
    elif choice == "3":
        num = int(input("\nEnter a number to reverse it: "))
        result = mymath.reverse_number(num)
        print(f"The reverse of {num} is: {result}")
    elif choice == "4":
        num = int(input("\nEnter a number to check  even: "))
        if mymath.is_even(num):
            print(f"{num} is an even number.")
        else:
            print(f"{num} is not an even number.")
    elif choice == "5":
        print("\nExiting program. Thank you!")
        break
    else:
        print("\nInvalid choice. Please try again.")
print()