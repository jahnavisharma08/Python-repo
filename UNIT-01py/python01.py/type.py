n=57
isprime=True
for i in range(2,n):
    if n%i==0:
        isprime=False
if isprime:
    print('prime')
else:
    print("not prime")


n=5
for i in range(n):
    for k in range(n):
        if   k==i :
            print("*",end='')
        print(' ',end='')
    print()