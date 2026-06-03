a3 = "the statment is make a lot of money"
a2 = "buy now"
a1 = "click this"

amol = input("enter the comment : ")

if((a1 in amol) or (a2 in amol) or (a3 in amol)):
    print("this is a spam")
else:
    print("this is not a spam")
