def longest_word(lst):
    max_len=0
    longest=""
    for i in lst:
        if len(i)>max_len:
            max_len=len(i)
            longest=i
    return longest

sen=input("Enter a sentence:")
lst=sen.split()
print("Longest word is:", longest_word(lst))