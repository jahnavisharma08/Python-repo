lst1=[]
lst1.append([12,64,86,95,60])
print(lst1)



name=['hailey','beily','sun','moon']
name.insert(2,'stars')
print(name)


lst2=[85,86,4,46,73,90,44]
lst2.remove(4)
print(lst2)


lst3=[54,83,77,84,99]
last=lst3.pop()
print('the last train =',last)


lst4=[6,3,4,7,5,8,4,4,5,4,4]
print(lst4.count(4))



lst5=[53,646,76,77,34,213]
lst5.sort()
print('assending order = ',lst5)
lst5.sort(reverse=True)
print('desanding order =',lst5)

lst6=['abc','def','hbd','jhsbh','jhdv','sgyusg']
print(lst6.index('hbd'))
new=lst6.copy()
new.insert(2,156)
print('new list with changes =',new)
print('oringinal one =',lst6)

lst7=[8722,8273,93534]
lst6.extend(lst7)
print('the extended list=',lst6)

lst6.clear()
print(lst6)

lst8=[7864,98374,9834,2523,32415]
print(len(lst8))



print(7864 in lst8)


tup=('bhilai','raipur','ranchi','mumbai')
tup.insert(3,'waijak')
print(tup)
#tuple is immutable

