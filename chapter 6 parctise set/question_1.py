a=int(input("enter the number 1: "))
b=int(input("enter the number 2: "))
c=int(input("enter the number 3: "))
d=int(input("enter the number 4: "))

if(a>b and a>c and a>d):
    print("a is the greatest no.")
if(b>a and b>c and b>d):
    print("b is the grestest no.")
if(c>a and c>b and c>d):
    print('c is the gretest no.')
if(d>a and d>b and d>c):
    print("d is the gretest no")
else:
    print(" the no. is invalid")