rw=int(input("Enter a number:"))
#Floyd triangle
num=1
for i in range(1,rw+1):
    for j in range(i):
        print(num, end=' ')
        num += 1
    print()