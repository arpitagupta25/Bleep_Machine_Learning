def average(lst):
    sm=0
    for i in lst:
        sm+=i
    return (sm)/len(lst)

lst=[]
while True:
    try:
        n=input("Enter a number:")
        if n=="stop":
            break
        else:
            lst.append(int(n))
    except ValueError:
        print("Invalid entry")

print()
print(f'Maximum number:{max(lst)}')
print(f'Minimum number:{min(lst)}')
print(f'Average:{average(lst)}')
