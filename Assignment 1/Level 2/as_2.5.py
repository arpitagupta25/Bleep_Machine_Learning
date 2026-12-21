lst=eval(input("Enter a list:"))
lst_len=[i for i in lst if len(i.strip())!=0]
print(lst_len)