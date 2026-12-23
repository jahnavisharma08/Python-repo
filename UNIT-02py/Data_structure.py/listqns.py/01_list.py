# marks=[49,67,85,99,85]
# print(marks[4])
# print(marks)
# print("after rechecking")
# marks[4]=98
# print(marks)
# mark_st="6734657387487"
# mark_st[1]="7"


# student=['jahnavi','0222',"delhi",66876759879437569]
# print(student[0])
# print(student[1])
# print(student[2])
# print(student[3])


marks=[75,9857,98587,89,987]
# print(marks[0:4])
# print(75 in marks)
for i in marks:
    print(i)
for j in range(0,len(marks)):
     print(marks[j])


student=[[87,88,66,75],[76,54,90,43]]
print(student[0][1])


name=['apple','mango','banana','kiwi']
name.insert(2,'grapes')
print(name)
name.append('old')
print(name)
name.extend(['hii','hey'])
print(name)
name2=['pea','ocra','chilli']
name.extend(name2)
print(name)
name.remove('hii')
print(name)
name.pop(3)
print(name)
print(name.index('hey'))
print(name.count('apple'))
name.sort()
print(name)
print(name.sort(reverse=True))




num=[10,83,73,32,53,36]
num.sort()
print(num)
num.sort(reverse=True)
print(num)
num1=sorted(num)#it doesnt change the original data
print(num1)
print(num)
new2=num.copy()
new2.remove(83)
print('new2=',new2)
print(num)