def gcd_num(a,b):
    gcd=1
    for i in range(1,min(a,b)+1):
        if a%i==0 and b%i==0:
            gcd=i
    return gcd

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print("GCD of", a, "and", b, "is:", gcd_num(a, b))