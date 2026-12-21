def str_rev(str):
    if str=="":
        return ""
    else:
        return str[-1] + str_rev(str[:-1])

str_org=input("Enter a string:")
str=str_org
str_rev=str_rev(str)
if str_org==str_rev:
    print("Palindrome")
else:
    print("Not a palindrome")

