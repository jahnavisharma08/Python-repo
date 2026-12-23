lst=[[1,1],[1,2]]
count=0
row=0
for i in range(0,len(lst)) :
    for j in range (0,len(lst[i])):
       if row==i:
           count+=lst[i][j]
print(count)