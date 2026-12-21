un=float(input("Enter the no of units:"))
cst=50.00 #minimum cost
if un>=500:
    cst+=10
elif un<500 and un>=200:
    cst+=7
elif un<200 and un>=100:
    cst+=5
else:
    cst+=3

print("Your total bill is: Rs",cst)