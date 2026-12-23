lst=[[23,22,25],[34,36,37],[67,89,34]]
count=0
row=1
for i in range(0,len(lst)) :
    for j in range (0,len(lst[i])):
       if row==i:
           count+=lst[i][j]
print(count)