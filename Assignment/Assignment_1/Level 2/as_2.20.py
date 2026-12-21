while True:
        print('''
            1.Addition
            2.Subtraction
            3.Multiplication
            4.Division
            5. Modulus
            6. Floor Division
            7.Exit
        ''')
        choice=int(input("Enter your choice:"))
        if choice==1:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print("Addition:",a+b)
        elif choice==2:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print("Subtraction:",a-b)
        elif choice==3:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print("Multiplication:",a*b)
        elif choice==4:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            try:
                print("Division:",a/b)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")
        elif choice==5:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            try:
                print("Modulus:",a%b)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")
        elif choice==6:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            try:
                print("Floor Division:",a//b)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")
        elif choice==7:
            break
        else:
            print("Invalid choice. Please enter a valid option.")