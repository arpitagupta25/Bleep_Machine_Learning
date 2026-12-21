def second_largest(lst):
    if len(lst)<2:
        return "List must contain at least two elements."
    else:
        lst.sort(reverse=True)
        return "Second largest element is: " + str(lst[1])

lst=eval(input("Enter a list:"))
print( second_largest(lst))