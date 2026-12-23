n=245
rev=0

print(f"the reverse of {n} =")
while n>0:
   digit=n %10
   rev=rev*10+digit
   print(digit,end='')
   n=n//10
print ()
   
     