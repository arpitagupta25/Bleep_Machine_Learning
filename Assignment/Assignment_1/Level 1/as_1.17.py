lst=eval(input("Enter a list:"))
for i in lst:
    cnt=0
    for j in lst:
        if i==j:
            cnt+=1
            if cnt>1:
                lst.remove(j)

print(lst)