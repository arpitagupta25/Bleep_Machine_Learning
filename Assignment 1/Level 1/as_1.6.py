str=input("Enter a string:")
print("\n First three characters:")
for i in range(3):
    print(str[i],end="")

print("\n Last three characters:")
for i in range(-1,-4,-1):
    print(str[i],end="")

print("\n Alternate characters:")
for i in range(0,len(str),2):
    print(str[i],end="")
