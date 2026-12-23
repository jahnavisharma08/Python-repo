age=int(input('enter your age ='))
day=input("enter the today day in small letter=")
if age >= 18:
    if day=='wednesday':
        print("your ticket price =",12-2)
    else:
        print("your ticket price=",12)
elif age<= 8:
     if day=='wednesday':
            print("your ticket price =",8-2)
     else:
            print("your ticket price=",8)
else:
     print("invalid age")           
         
     
    







    