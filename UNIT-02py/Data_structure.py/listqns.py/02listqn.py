stu=[[23,24,25],[55,56,57,58],[64,63,78,65,74]]
even=[]
print(stu[0])
print(stu[1])
print(stu[2])
for i in range(0,len(stu)):
    for j in stu[i]:
        if j%2==0:
            even.append(j)
            print(j)
print(even)