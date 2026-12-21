def sum_num(n):
    if n<=0:
        return 0
    else:
        rem=n%10
        n=n//10
        return rem + sum_num(n)

num=int(input("Enter a number:"))
print("Sum of digits:", sum_num(num))
