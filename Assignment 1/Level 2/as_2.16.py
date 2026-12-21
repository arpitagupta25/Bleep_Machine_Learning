num1=int(input("Enter a number:"))
num2=int(input("Enter another number:"))
try:
    div=num1/num2
    print("Division:",div)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")