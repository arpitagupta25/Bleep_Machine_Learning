def sortting_lst(lst):
    for i in range(len(lst)):
        for j in range(len(lst)-1):
            if lst[j]>lst[j+1]:
                lst[j],lst[j+1]=lst[j+1],lst[j]
    return lst

lst=eval(input("Enter a list:"))
print("Sorted list:", sortting_lst(lst))