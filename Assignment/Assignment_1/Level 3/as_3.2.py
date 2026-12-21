def fibonacci(n):
    if n<=0:
        raise ValueError("Input should be a positive integer.")
    elif n==1:
        return 0
    elif n==2: 
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

try:
    num=int(input("Enter a number to generate Fibonacci series:"))
    print("Fibonacci series:")
    for i in range(1,num+1):
        print(fibonacci(i), end=" ")
except ValueError as e:
    print(e)