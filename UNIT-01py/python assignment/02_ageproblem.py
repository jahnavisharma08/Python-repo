age=int(input("enter your age ="))
if age<=0:
     print("Invaild")
else:
     if age<13:
        print("child")
     elif age>=13 and age<=19:
        print ('teenage')
     elif age>=20 and age<=59:
        print ('adult')
     elif age>=60 and age<=134:
        print ('senior')
     else:
        print('not possible')