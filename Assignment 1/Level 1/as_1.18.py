lst=eval(input("Enter a list:"))
if len(lst)<2:
    print("List must contain at least two elements.")
else:
    lst.sort()
    print("Second largest element is:", lst[-2])
    print("Second smallest element is:", lst[1])
