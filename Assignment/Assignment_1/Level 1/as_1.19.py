lst=eval(input("Enter a list:"))
even=[]
odd=[]
for i in lst:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print("Even list:", even)
print("Odd list:", odd)
