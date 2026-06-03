marks1= int(input("enter your marks 1:"))
marks2= int(input("enter your marks 2:"))
marks3= int(input("enter your marks 3:"))

total_percenatge=(marks1 + marks2 + marks3)/300
if(total_percenatge>=40 and marks1>=33 and marks2>=33 and marks3>= 33):
    print("you are pass good boy")
else:
    print("you are fail try agaian")
