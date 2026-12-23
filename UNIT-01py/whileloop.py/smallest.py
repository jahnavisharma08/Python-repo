n=987

smallest=n
while n>0:
    d=n%10
   
    if d<=smallest:
          smallest=d
    n=n//10
print(smallest)