N=int(input("Enter no of rows:"))
rw=1
str=0
#Upper triangle
while rw<=N:
    print(" "*(N-rw),end="")
    print("*"*(2*str+1),end="")
    str+=1
    rw+=1
    print()

rw-=2
str-=1

#Lower triangle
while rw!=0:
    print(" "*(N-rw),end="")
    print("*"*(2*(str)-1),end="")
    str-=1
    rw-=1
    print()