num=input("Enter a number: ")
num_len=len(num)
sum_num=0
for i in range(num_len):
    sum_num+=int(num[i])**num_len

if sum_num==int(num):
    print("Armstrong number")
else:
    print("Not an Armstrong number")