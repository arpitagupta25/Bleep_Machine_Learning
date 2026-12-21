def merge_lst_removeduplicates(lst1,lst2):
    merged_lst=lst1+lst2
    return list(set(merged_lst))

lst1=eval(input("Enter list1:"))
lst2=eval(input("Enter list2:"))
print("Merged list after removing duplicates:", merge_lst_removeduplicates(lst1,lst2))
