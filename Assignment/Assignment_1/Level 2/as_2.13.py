def freq(lst1):
    freq= []
    for i in lst1:
        cnt=0
        for j in lst1:
            if i==j:
                cnt+=1
        if (i,cnt) not in freq:
            freq.append((i,cnt))
    return freq
lst1=eval(input("Enter list1:"))
print("Frequency of elements:", freq(lst1))
