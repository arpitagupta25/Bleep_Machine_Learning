str=input("Enter a string:")
vw=cst=dgt=spc=0
for i in range(len(str)):
    if str[i] in "aeiouAEIOU":
        vw+=1
    elif str[i] in "0123456789":
        dgt+=1
    elif str[i] in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        cst+=1
    else:
        spc+=1

print("Number of Vowels:",vw)
print("Number of Consonants:",cst)
print("Number of Digits:",dgt)
print("Number of Special Characters:",spc)
