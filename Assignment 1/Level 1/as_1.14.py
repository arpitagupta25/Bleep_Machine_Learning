num=int(input("Enter a number:"))
lst=[]
for i in range(1,num):
    if num%i==0:
        lst.append(i)

sm=0
for i in lst:
    sm+=i

if sm==num:
    print(num,"is a perfect number")
else: 
    print(num,"is not a perfect number")