str=input("Enter a string:")
dict={}
for i in str:
    cnt=0
    for j in str:
        if i==j:
            cnt+=1
    dict[i]=cnt

for key in dict:
    print(key,"=",dict[key])