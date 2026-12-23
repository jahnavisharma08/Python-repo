n=98
largest=-1
while n>0:
    d=n%10
   
    if d>=largest:
        largest=d
    n=n//10
print(largest)