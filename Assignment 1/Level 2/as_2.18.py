try:
    lst=eval(input("Enter a list:"))
    idx=int(input("Enter an index:"))
    print(f'Element at index {idx} is {lst[idx]}')
except IndexError:
    print("Invalid index.")

