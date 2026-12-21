def missing(lst1,n):
    missing_elements = []
    if n>=max(lst1):
        for i in range(0,n+1):
            if i not in lst1:
                missing_elements.append(i)
        return missing_elements
    else:
        return "Number is less than the maximum element in the list."
lst1=eval(input("Enter list1:"))
N=int(input("Enter number:"))
print("Missing elements:", missing(lst1,N))
