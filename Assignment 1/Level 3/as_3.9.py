def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

lst=eval(input("Enter a nested list:"))
print("Flatten List:",flatten(lst))
