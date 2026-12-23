n=5
for i in range(1,6):
    for j in range(0,n-i):
        print(" " ,end='')
    
    for j in range(1,i+1):
        print(j,end='')

    for j in range(i-1,0,-1):
     print(j,end='')
    print()







n = 5

for i in range(n):
    for j in range(n):
        if j == i or j == n - i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
    