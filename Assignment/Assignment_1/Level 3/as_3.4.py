def str_rev(str):
    if str=="":
        return ""
    else:
        return str[-1] + str_rev(str[:-1])

str=input("Enter a string:")
print("Reversal of string:", str_rev(str))

