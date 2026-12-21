try:
    f=open("demo.txt","r")
    print(f.read())
except FileNotFoundError as ef:
    print(ef)