def check_prime(num):
    if num==2:
        return True
    else:
        for i in range(2,num):
            if num%i==0:
                return False
            return True

n=int(input("Enter a number:"))
print(check_prime(n))

