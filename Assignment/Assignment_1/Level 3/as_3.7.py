def prime(i):
    cnt=0
    for j in range(1,i+1):
        if (i%j==0):
            cnt+=1
    return cnt

n=int(input("Enter a number:"))
lst=[i for i in range(2,n+1) if prime(i)<=2]

print("List of prime numbers is:",lst)
