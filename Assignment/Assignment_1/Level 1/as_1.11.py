N=int(input("Enter a number:"))
for i in range(1,N+1): 
    cnt=0
    for j in range(1,N+1): 
        if (i%j==0):
            cnt+=1
    if cnt==2:
        print(i)