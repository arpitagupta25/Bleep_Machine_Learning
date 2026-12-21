str=input("Enter a string:")
cnt=0
for i in str:
    if i==" ":
        cnt+=1
str=str.strip()
print("The number of words in the string is:",cnt+1)
