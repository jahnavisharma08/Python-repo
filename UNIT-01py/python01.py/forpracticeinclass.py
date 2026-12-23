n=5
l=-1
s=n
for i in range (1,n+1):
    value=int(input("enter the no ="))
    if value>l:
        s=l
        l=value
    elif value>s and value!=l:
        s=value
print('second largest no. =',s)
print("largest no. =",l)







