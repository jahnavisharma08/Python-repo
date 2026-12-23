n=1551
u=5
c=0
while n>0:
    h=n%10
    if h==u:
        c+=1
    n=n//10    
print('count',c)