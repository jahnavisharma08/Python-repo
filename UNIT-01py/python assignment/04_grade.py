marks=int(input('enter your marks='))
if marks>=101:
   print("invalid score")
   exit()
if marks>=90:
   print('grade is A')
elif marks >=80 and marks<90:
   print ('grade is b')
elif marks >=70 and marks <80:
   print ('grade is c')
elif marks>=60 and marks<70:
   print ('grade is d')
else :
    print ('grade is e')