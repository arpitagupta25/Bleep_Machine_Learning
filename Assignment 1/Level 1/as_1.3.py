num1,num2,num3=map(int,input("Enter three numbers:").split())
lst=[]
lst.extend([num1,num2,num3])
lst.sort(reverse=True)
print("The largest number is:",lst[0])
print("The second largest number is:",lst[1])
