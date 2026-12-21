lst=eval(input("Enter a list:"))
K=int(input("Enter the value of K:"))
new_lst=lst[K:]+lst[:K]
print("New list after left rotating K elements from the front:", new_lst)
