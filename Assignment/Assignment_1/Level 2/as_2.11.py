def common(lst1,lst2):
    common_elements = []
    for i in lst1:
        if i in lst2:
            common_elements.append(i)
    return common_elements

lst1=eval(input("Enter list1:"))
lst2=eval(input("Enter list2:"))
print("Common elements:", common(lst1,lst2))
