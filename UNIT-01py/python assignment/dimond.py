n=int(input("enter the no. ="))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        print('x',end='')
    for j in range(i-1,0,-1):
        print('x',end='')
    print()
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end='')
    for j in range(1,i+1):
        print('x',end='')
    for j in range(i-1,0,-1):
        print('x',end='')
    print()