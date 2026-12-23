n=5 #no. of rows
for i in range (1,n+1):
    for j in range (1,i+1):
        print('*',end='')
    print()


#reverse rightangle-triangle
n=5
for i in range (n,0,-1):
    for j in range (i):
        
        print('*',end='')
    print()


#hollow right-angle-triangle
n=5
for i in range (1,n+1):
    for j in range (1,i+1):
        if j==1 or j==i or i==n:
            print('*',end='')
        else:
            print(' ',end='')
        
    print()


#no.pattern
n=6
for i in range (1,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()